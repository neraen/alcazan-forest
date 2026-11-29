import http from '../http';

/** Livre des exploits — port de `services/SuccesApi.js`. Le serveur fait foi sur tout. */
export type LigneRecompense = { type: string; label: string; quantity: number };

export type Palier = {
  code: string;
  nom: string;
  seuil: number | null;
  points: number;
  recompense: LigneRecompense[];
  etat: 'en_cours' | 'obtenu_a_reclamer' | 'reclame';
  misEnAvant: boolean;
};

export type Succes = {
  code: string;
  nom: string;
  description: string;
  icone: string;
  masque: boolean;
  archive: boolean;
  valeur: number;
  unite: string;
  provenance: string | null;
  conditions: { libelle: string; valeur: number; seuil: number; remplie: boolean }[];
  suivi: boolean;
  paliers: Palier[];
  prochain: { code: string; nom: string; seuil: number } | null;
  aReclamer: number;
};

export type Livre = {
  ouvert: boolean;
  points: number;
  aReclamer: number;
  proches: string[];
  suivisMax: number;
  misEnAvantMax: number;
  categories: { famille: string; label: string; succes: Succes[] }[];
};

export type Reclamation = {
  remis: { palierCode: string; libelle: string; rewards: LigneRecompense[]; deja: boolean }[];
  refus: { libelle: string; message: string }[];
  money: number;
  livre: Livre;
};

const post = <T>(chemin: string, payload: object = {}) =>
  http.post<T>(`succes/${chemin}`, payload).then((r) => r.data);

export const livre = () => post<Livre>('livre');
export const suivre = (code: string, actif: boolean) => post<Livre>('suivre', { code, suivre: actif });
/** `palierCode` vide = tout réclamer. */
export const reclamer = (palierCode = '') => post<Reclamation>('reclamer', { palierCode });
export const mettreEnAvant = (palierCode: string, montrer: boolean) =>
  post<Livre>('mettre-en-avant', { palierCode, montrer });
export const vitrine = (id: number) =>
  post<{ exploits: { palierCode: string; libelle: string; points: number }[] }>('vitrine', { id });
