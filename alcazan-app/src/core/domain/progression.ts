import type { LigneRecompense } from '../api/succes';
import { nombre } from './texte';

/** Mises en forme de progression — port de `succesUtils.js` et `banqueUtils.js`. Aucune règle. */

export function libelleRecompense(lignes: LigneRecompense[] = []): string {
  return lignes
    .map((ligne) => {
      if (ligne.type === 'or') return `${nombre(ligne.quantity)} or`;
      if (ligne.type === 'cosmetique') return `« ${ligne.label} »`;
      return `${ligne.quantity} × ${ligne.label}`;
    })
    .join(' · ');
}

export const seuilLisible = (seuil: number, unite: string) =>
  unite === 'niveau' ? `niveau ${nombre(seuil)}` : `${nombre(seuil)} ${unite}`;

export function chance({ numerateur, denominateur }: { numerateur: number; denominateur: number }): string {
  if (numerateur <= 0) return 'ne tombe plus';
  const un = Math.round(denominateur / numerateur);
  return un <= 1 ? 'à chaque fois' : `1 chance sur ${nombre(un)}`;
}

/** « 1 234 567 » depuis une chaîne décimale, sans perdre un chiffre. */
export const orLisible = (valeur: string | number | null | undefined) =>
  String(valeur ?? '0').replace(/\B(?=(\d{3})+(?!\d))/g, ' ');

export function montantValide(saisie: string, max: number): number | null {
  if (!/^\d{1,10}$/.test(saisie.trim())) return null;
  const montant = Number(saisie);
  return montant >= 1 && montant <= max ? montant : null;
}

export const retirable = (solde: string) =>
  solde.length > 10 ? 2147483647 : Math.min(Number(solde), 2147483647);

export const fraction = (reste: number, diviseur: number) =>
  String(Math.round((reste / diviseur) * 10000) / 10000).replace('.', ',');

/** Prix à l'unité ; « — » quand il n'y a rien à dire, jamais zéro. */
export const prixUnite = (valeur: number | null | undefined) =>
  valeur === null || valeur === undefined
    ? '—'
    : `${String(Math.round(valeur * 100) / 100).replace('.', ',')} or`;

const MOIS = ['janv.', 'févr.', 'mars', 'avr.', 'mai', 'juin', 'juil.', 'août', 'sept.', 'oct.', 'nov.', 'déc.'];

/** Instant ISO en date courte, dans le fuseau du téléphone. */
export function dateCourte(iso: string): string {
  const d = new Date(iso);
  const deux = (n: number) => String(n).padStart(2, '0');
  return `${d.getDate()} ${MOIS[d.getMonth()]}, ${deux(d.getHours())}:${deux(d.getMinutes())}`;
}
