import { Image } from 'expo-image';
import { useCallback, useEffect, useState } from 'react';
import { AppState, ScrollView, StyleSheet, Text, TextInput, View } from 'react-native';

import * as banqueApi from '@/src/core/api/banque';
import type { EtatBanque, Mouvement } from '@/src/core/api/banque';
import { dateCourte, fraction, montantValide, orLisible, retirable } from '@/src/core/domain/progression';
import { messageErreur } from '@/src/core/http';
import { avatarPnj } from '@/src/core/media';
import { useAppDispatch } from '@/src/core/store';
import { updateJoueurState } from '@/src/core/store/actions';
import Chip from '@/src/ui/Chip';
import GameButton from '@/src/ui/GameButton';
import { champStyle } from '@/src/ui/SearchField';
import { useToast } from '@/src/ui/toast/ToastProvider';
import { colors, fonts, radius, spacing } from '@/src/ui/tokens';
import { Chargement } from '@/src/ui/Vide';

type Geste = 'depot' | 'retrait' | null;

function replique(etat: EtatBanque, geste: Geste): string {
  if (geste === 'depot') return "Enfin quelqu'un qui comprend la beauté d'une porte de coffre fermée !";
  if (geste === 'retrait') return "Retirer ? Maintenant ? Mais vos pièces commençaient tout juste à s'attacher à moi.";
  if (!etat.compte) return 'Votre argent dort ? Scandaleux. Chez moi, il travaille. Principalement pour ma réputation.';
  if ((etat.contrat?.tauxPointsBase ?? 0) >= 3) return "J'avais prévu cette embellie. Je prévois toutes les embellies, après vérification.";
  return 'Une croissance discrète. Les grandes fortunes détestent faire du bruit.';
}

/**
 * Comptoir de la Banque des Racines — port de `banqueModal/Comptoir.jsx`, partagé par l'écran Banque
 * et le dialogue d'Octave. Gestes à GAUCHE et en haut (le clavier couvre le bas), contrat et
 * mouvements à droite. L'estimation n'est jamais présentée comme un solde.
 */
export default function Comptoir() {
  const dispatch = useAppDispatch();
  const toast = useToast();
  const [etat, setEtat] = useState<EtatBanque | null>(null);
  const [mouvements, setMouvements] = useState<Mouvement[]>([]);
  const [suivant, setSuivant] = useState<number | null>(null);
  const [saisie, setSaisie] = useState('');
  const [geste, setGeste] = useState<Geste>(null);
  const [occupe, setOccupe] = useState(false);

  const lire = useCallback(
    (avant = 0) =>
      banqueApi.historique(avant).then((page) => {
        setMouvements((avantes) => (avant > 0 ? [...avantes, ...page.mouvements] : page.mouvements));
        setSuivant(page.suivant);
      }),
    [],
  );

  const charger = useCallback(
    () =>
      banqueApi
        .etat()
        .then((frais) => {
          setEtat(frais);
          dispatch(updateJoueurState({ money: frais.bourse }));
          return frais.compte ? lire() : undefined;
        })
        .catch(() => toast.error('La banque est inaccessible.')),
    [dispatch, lire, toast],
  );

  useEffect(() => {
    charger();
    // Minuit UTC a pu passer pendant que l'app dormait.
    const abonnement = AppState.addEventListener('change', (etatApp) => {
      if (etatApp === 'active') charger();
    });
    return () => abonnement.remove();
  }, [charger]);

  const agir = async (appel: () => Promise<{ etat: EtatBanque } | EtatBanque>, quoi: Geste) => {
    if (occupe) return;
    setOccupe(true);
    try {
      const reponse = await appel();
      const frais = 'etat' in reponse ? reponse.etat : reponse;
      setEtat(frais);
      setGeste(quoi);
      setSaisie('');
      dispatch(updateJoueurState({ money: frais.bourse }));
      await lire();
    } catch (erreur) {
      toast.error(messageErreur(erreur, "L'opération n'a pas abouti."));
      await charger();
    } finally {
      setOccupe(false);
    }
  };

  if (etat === null) return <Chargement />;

  const { compte, contrat } = etat;
  const maxRetrait = compte ? retirable(compte.solde) : 0;
  const depot = montantValide(saisie, etat.bourseDisponible);
  const retrait = montantValide(saisie, maxRetrait);

  return (
    <View style={styles.corps}>
      <ScrollView style={styles.gauche} contentContainerStyle={styles.contenu} keyboardShouldPersistTaps="handled" automaticallyAdjustKeyboardInsets>
        {!!etat.motifFermeture && <Text style={styles.avis}>{etat.motifFermeture}</Text>}
        {compte?.rattrapage && <Text style={styles.avis}>La banque met votre compte à jour.</Text>}

        {compte ? (
          <>
            <View style={styles.soldes}>
              <Solde label="En banque" valeur={orLisible(compte.solde)} detail={`+ ${fraction(compte.reste, compte.resteDiviseur)} en fraction`} />
              <Solde
                label="En bourse"
                valeur={orLisible(etat.bourse)}
                detail={etat.bourseDisponible < etat.bourse ? `${orLisible(etat.bourseDisponible)} disponibles` : 'disponible'}
              />
            </View>
            <TextInput
              value={saisie}
              onChangeText={(texte) => setSaisie(texte.replace(/[^0-9]/g, ''))}
              placeholder="Montant"
              placeholderTextColor={colors.textDim3}
              keyboardType="numbers-and-punctuation"
              returnKeyType="done"
              selectTextOnFocus
              editable={!occupe}
              style={styles.saisie}
              accessibilityLabel="Montant en pièces d'or"
            />
            <View style={styles.rangee}>
              <Chip label="Toute ma bourse" disabled={occupe} onPress={() => setSaisie(String(etat.bourseDisponible))} />
              <Chip label="Tout mon compte" disabled={occupe} onPress={() => setSaisie(String(maxRetrait))} />
            </View>
            <View style={styles.rangee}>
              <GameButton variant="solid" style={styles.remplir} disabled={depot === null || !etat.disponible} loading={occupe} onPress={() => agir(() => banqueApi.deposer(depot!), 'depot')}>
                Déposer
              </GameButton>
              <GameButton style={styles.remplir} disabled={retrait === null} loading={occupe} onPress={() => agir(() => banqueApi.retirer(retrait!), 'retrait')}>
                Retirer
              </GameButton>
            </View>
            <Text style={styles.note}>Intérêts reçus depuis l’ouverture : {orLisible(compte.interets)} or.</Text>
          </>
        ) : (
          <>
            <Text style={styles.titre}>Ouvrir un compte</Text>
            <Text style={styles.texte}>Gratuit. Retraits libres, sans délai et sans frais.</Text>
            {etat.conditions.map((condition) => (
              <Text key={condition.code} style={[styles.texte, condition.remplie && styles.remplie]}>
                {condition.remplie ? '✓ ' : '· '}
                {condition.libelle}
              </Text>
            ))}
            <GameButton
              variant="solid"
              disabled={!etat.disponible || etat.conditions.some((c) => !c.remplie)}
              loading={occupe}
              onPress={() => agir(banqueApi.ouvrir, null)}>
              Signer le contrat
            </GameButton>
          </>
        )}
      </ScrollView>

      <ScrollView style={styles.droite} contentContainerStyle={styles.contenu}>
        <View style={styles.accueil}>
          <Image source={{ uri: avatarPnj('octave.png') }} style={styles.octave} contentFit="contain" />
          <Text style={styles.replique}>« {replique(etat, geste)} »</Text>
        </View>
        {!!contrat && (
          <View style={styles.bloc}>
            <Text style={styles.titre}>Le contrat du jour — « {contrat.humeur} »</Text>
            <Text style={styles.texte}>
              {String(contrat.tauxPourcent).replace('.', ',')} % par jour, le même pour tous. Plafond rémunéré : {orLisible(contrat.plafond)} or.
            </Text>
            <Text style={styles.texte}>Clôture : {dateCourte(contrat.cloture)}.</Text>
            {contrat.assiette !== null && (
              <Text style={styles.texte}>
                Assiette : {orLisible(contrat.assiette)} or, votre plus bas solde du jour. À la clôture, environ {orLisible(contrat.interetsEstimes)} or.
              </Text>
            )}
            <Text style={styles.note}>
              Retirer fait baisser l’assiette du jour, et redéposer ne la remonte pas. Un dépôt d’aujourd’hui rapporte à partir de demain. Les fractions s’additionnent.
            </Text>
          </View>
        )}
        {mouvements.map((mouvement) => (
          <View key={mouvement.id} style={styles.mouvement}>
            <Text style={[styles.note, styles.remplir]}>
              {mouvement.label} · {mouvement.jour ?? dateCourte(mouvement.creeLe)}
            </Text>
            <Text style={[styles.montant, mouvement.type === 'retrait' && styles.sortie]}>
              {mouvement.type === 'retrait' ? '−' : '+'}
              {orLisible(mouvement.montant)}
            </Text>
          </View>
        ))}
        {suivant !== null && (
          <GameButton variant="ghost" onPress={() => lire(suivant)}>
            Plus anciens
          </GameButton>
        )}
      </ScrollView>
    </View>
  );
}

function Solde({ label, valeur, detail }: { label: string; valeur: string; detail: string }) {
  return (
    <View style={styles.solde}>
      <Text style={styles.note}>{label}</Text>
      <Text style={styles.soldeValeur} numberOfLines={1} adjustsFontSizeToFit>
        {valeur}
      </Text>
      <Text style={styles.note} numberOfLines={1}>
        {detail}
      </Text>
    </View>
  );
}

const styles = StyleSheet.create({
  corps: { flex: 1, flexDirection: 'row' },
  gauche: { flex: 1, borderRightWidth: 1, borderRightColor: colors.goldDivider },
  droite: { flex: 1.15 },
  contenu: { padding: spacing.md, gap: spacing.sm + 2 },
  avis: { fontFamily: fonts.bodyBold, fontSize: 12, color: colors.goldHover },
  soldes: { flexDirection: 'row', gap: spacing.sm },
  solde: { flex: 1, gap: 2, padding: spacing.sm + 2, borderRadius: radius.card, borderWidth: 1, borderColor: colors.goldCardBorder, backgroundColor: colors.panelInner },
  soldeValeur: { fontFamily: fonts.title, fontSize: 19, color: colors.gold },
  saisie: { ...champStyle, minHeight: 44, fontSize: 18 },
  rangee: { flexDirection: 'row', gap: spacing.sm },
  remplir: { flex: 1 },
  titre: { fontFamily: fonts.title, fontSize: 14, color: colors.gold },
  texte: { fontFamily: fonts.body, fontSize: 12.5, lineHeight: 18, color: colors.textDim },
  remplie: { color: colors.success },
  note: { fontFamily: fonts.body, fontSize: 11.5, lineHeight: 16, color: colors.textFaint },
  accueil: { flexDirection: 'row', alignItems: 'center', gap: spacing.md },
  octave: { width: 60, height: 60 },
  replique: { flex: 1, fontFamily: fonts.body, fontStyle: 'italic', fontSize: 12.5, lineHeight: 18, color: colors.text },
  bloc: { gap: spacing.xs + 2, padding: spacing.md, borderRadius: radius.card, borderWidth: 1, borderColor: colors.goldCardBorder, backgroundColor: colors.panelInner },
  mouvement: { flexDirection: 'row', alignItems: 'center', gap: spacing.sm, paddingHorizontal: spacing.sm, paddingVertical: 5, borderRadius: radius.slot, backgroundColor: colors.rowBg },
  montant: { fontFamily: fonts.bodyBold, fontSize: 12.5, color: colors.bonus },
  sortie: { color: colors.textDim },
});
