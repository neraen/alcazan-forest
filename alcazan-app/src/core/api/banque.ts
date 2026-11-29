import http from '../http';
import { posterUneFois } from '../requete';

/**
 * Banque — port de `services/BanqueApi.js`. Les soldes sont des CHAÎNES : un BIGINT dépasse les
 * entiers sûrs de JavaScript, on ne les passe jamais par `Number()` pour les afficher.
 */
export type EtatBanque = {
  disponible: boolean;
  motifFermeture: string | null;
  conditions: { code: string; libelle: string; remplie: boolean }[];
  bourse: number;
  bourseDisponible: number;
  compte: {
    solde: string;
    reste: number;
    resteDiviseur: number;
    regleJusqua: string;
    minimumDuJour: string;
    rattrapage: boolean;
    interets: string;
  } | null;
  contrat: {
    humeur: string;
    tauxPointsBase: number;
    tauxPourcent: number;
    plafond: string;
    cloture: string;
    assiette: string | null;
    interetsEstimes: string | null;
  } | null;
};

export type Mouvement = {
  id: number;
  type: 'depot' | 'retrait' | 'interet';
  label: string;
  montant: string;
  soldeApres: string;
  jour: string | null;
  creeLe: string;
};

export const etat = () => http.post<EtatBanque>('banque/etat', {}).then((r) => r.data);
export const ouvrir = () => http.post<EtatBanque>('banque/ouvrir', {}).then((r) => r.data);
export const deposer = (montant: number) => posterUneFois<{ etat: EtatBanque }>('banque/deposer', { montant });
export const retirer = (montant: number) => posterUneFois<{ etat: EtatBanque }>('banque/retirer', { montant });
export const historique = (avant = 0) =>
  http
    .post<{ mouvements: Mouvement[]; suivant: number | null }>('banque/historique', { avant })
    .then((r) => r.data);
