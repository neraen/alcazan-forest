import type { ResultatAttaque } from '@/src/core/types';

export type CombatFeedbackData = { id: number; valeur: number; soin: boolean; critique: boolean; xp: number };
const auditeurs = new Set<(resultat: CombatFeedbackData) => void>();
let numero = 0;
const positif = (n?: number) => Number.isFinite(Number(n)) ? Math.max(0, Number(n)) : 0;

/** Événement distinct du store : un rechargement de fiche ne rejoue pas le coup,
 * et deux attaques identiques déclenchent chacune une animation. */
export function annoncerCombat(resultat: ResultatAttaque) {
  const soin = resultat.soin != null;
  const donnees = {
    id: ++numero,
    valeur: positif(soin ? resultat.soin : resultat.damage),
    soin,
    critique: resultat.critique === true && !soin,
    xp: positif(resultat.experience),
  };
  auditeurs.forEach((recevoir) => recevoir(donnees));
}

export function ecouterCombat(recevoir: (resultat: CombatFeedbackData) => void) {
  auditeurs.add(recevoir);
  return () => { auditeurs.delete(recevoir); };
}
