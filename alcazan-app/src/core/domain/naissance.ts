/**
 * « 06/05/1990 » → « 1990-05-06 », ou null si la saisie n'est pas une date complète qui
 * existe. Confort de saisie : le serveur revérifie, l'âge compris.
 */
export function naissanceIso(saisie: string): string | null {
  const trouve = /^(\d{2})\/(\d{2})\/(\d{4})$/.exec(saisie.trim());
  if (!trouve) return null;
  const [, jour, mois, annee] = trouve;
  const date = new Date(Date.UTC(Number(annee), Number(mois) - 1, Number(jour)));
  const existe =
    date.getUTCFullYear() === Number(annee) &&
    date.getUTCMonth() === Number(mois) - 1 &&
    date.getUTCDate() === Number(jour);
  return existe ? `${annee}-${mois}-${jour}` : null;
}

/** Pose les barres pendant la frappe : « 0605 » → « 06/05 ». */
export function formaterNaissance(saisie: string): string {
  const chiffres = saisie.replace(/\D/g, '').slice(0, 8);
  return [chiffres.slice(0, 2), chiffres.slice(2, 4), chiffres.slice(4)].filter(Boolean).join('/');
}
