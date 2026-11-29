import http from '../http';
import { posterUneFois } from '../requete';

/** Reliques et souvenirs — port de `services/ButinApi.js`. Aucune chance ne part du client. */
export type Relique = {
  code: string;
  nom: string;
  categorie: string;
  histoire: string;
  objet: { id: number; nom: string; image: string };
  chance: { numerateur: number; denominateur: number };
  especes: { nom: string; boss: boolean }[];
  decouvertes: number;
  possede: number;
  cosmetique: { code: string; nom: string } | null;
  cosmetiquePossede: boolean;
  consommable: boolean;
};

export type Collection = {
  code: string;
  nom: string;
  description: string;
  especes: { nom: string }[];
  kills: number;
  killsParSouvenir: number;
  versLeProchain: number;
  souvenirs: number;
  souvenirsGagnes: number;
  souvenirsRequis: number;
  cosmetique: { code: string; nom: string };
  cosmetiquePossede: boolean;
  echangeable: boolean;
};

export type Chasse = {
  message?: string;
  collections: Collection[];
  reliques: Relique[];
  droits: { id: number; libelle: string; remisLe: string | null }[];
};

export const collections = () => http.post<Chasse>('butin/collections', {}).then((r) => r.data);
export const reclamer = (id: number) =>
  http.post<{ libelle: string; droits: Chasse['droits'] }>('butin/reclamer', { id }).then((r) => r.data);
export const consommer = (code: string) => posterUneFois<Chasse>('butin/consommer', { code });
export const echangerSouvenirs = (code: string) => posterUneFois<Chasse>('butin/souvenirs', { code });
