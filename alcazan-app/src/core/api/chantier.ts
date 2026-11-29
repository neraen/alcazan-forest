import http from '../http';
import { posterUneFois } from '../requete';
import type { LigneRecompense } from './succes';

/** Chantiers et bons de guilde — port de `services/ChantierApi.js`. */
export type Besoin = {
  code: string;
  type: 'bons' | 'item' | 'or';
  libelle: string;
  requis: number;
  fourni: number;
  restant: number;
  item: { type: string; id: number; image: { icone: string | null; position: string | null } } | null;
  disponible: number | null;
};

export type Etape = {
  position: number;
  nom: string;
  description: string;
  etat: 'achevee' | 'courante' | 'a_venir';
  besoins: Besoin[];
};

export type Bastion = {
  membre: boolean;
  ouvert: boolean;
  peutLancer?: boolean;
  notificationsMasquees?: boolean;
  projet?: {
    nom: string;
    visuel: string;
    recompense: LigneRecompense[];
    etapes: Etape[];
    prochaine: { nom: string; resultat: string } | null;
    annulable: boolean;
  } | null;
  propositions?: {
    code: string;
    nom: string;
    description: string;
    visuel: string;
    lancable: boolean;
    prerequis: string | null;
    recompense: LigneRecompense[];
  }[];
  acheves?: { nom: string; decor: string | null; visuel: string }[];
  chronique?: { id: number; texte: string; creeLe: string }[];
  droits: { id: number; libelle: string; recompense: LigneRecompense[]; reclameLe: string | null }[];
};

export type Bons = {
  actif: { nom: string; description: string; valeur: number; seuil: number; unite: string; pret: boolean } | null;
  quota: { max: number; restants: number; reset: string };
  propositions: { code: string; nom: string; description: string }[];
};

export type Complet = { bastion: Bastion; bons: Bons | null; message?: string; money?: number };

const post = (chemin: string, payload: object = {}) =>
  http.post<Complet>(`guilde/${chemin}`, payload).then((r) => r.data);

export const etat = () => post('projets');
export const lancer = (code: string) => post('projet/lancer', { code });
export const annuler = () => post('projet/annuler');
export const contribuer = (besoin: string, quantite: number) =>
  posterUneFois<Complet>('guilde/projet/contribuer', { besoin, quantite });
export const notifications = (actif: boolean) => post('projet/notifications', { actif });
export const reclamer = (id: number) => post('recompense/reclamer', { id });
export const accepterBon = (code: string) => post('bon/accepter', { code });
export const abandonnerBon = () => post('bon/abandonner');
export const remettreBon = () => posterUneFois<Complet>('guilde/bon/remettre');
