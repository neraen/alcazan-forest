import http from './http';

/**
 * Identifiant d'une action volontaire : neuf à chaque geste, le MÊME lors d'une reprise réseau.
 * Port de `services/progressionRequete.js` — c'est lui qui empêche de frapper, de déposer ou de
 * donner deux fois quand la réponse s'est perdue.
 */
export function nouvelleCle(): string {
  const alea = Array.from({ length: 12 }, () => Math.floor(Math.random() * 36).toString(36)).join('');
  return `${Date.now()}-${alea}`;
}

const ATTENTES_MS = [600, 1800];

/** Sans réponse, on réessaie avec la même clé ; un refus du serveur n'est jamais réessayé. */
export async function posterUneFois<T = any>(
  chemin: string,
  payload: Record<string, unknown> = {},
  requestId: string = nouvelleCle(),
): Promise<T> {
  for (let essai = 0; ; essai += 1) {
    try {
      const reponse = await http.post<T>(chemin, { ...payload, requestId });
      return reponse.data;
    } catch (erreur) {
      if ((erreur as { response?: unknown })?.response || essai >= ATTENTES_MS.length) throw erreur;
      await new Promise((resoudre) => setTimeout(resoudre, ATTENTES_MS[essai]));
    }
  }
}
