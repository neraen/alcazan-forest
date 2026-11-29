import { Image } from 'expo-image';
import { useCallback, useEffect, useState } from 'react';
import { AppState, ScrollView, StyleSheet, Text, TextInput, View } from 'react-native';

import * as chantierApi from '@/src/core/api/chantier';
import type { Besoin, Complet } from '@/src/core/api/chantier';
import { dateCourte, libelleRecompense } from '@/src/core/domain/progression';
import { nombre } from '@/src/core/domain/texte';
import { messageErreur } from '@/src/core/http';
import { imageItem, mediaUrl } from '@/src/core/media';
import { useAppDispatch } from '@/src/core/store';
import { updateJoueurState } from '@/src/core/store/actions';
import Chip from '@/src/ui/Chip';
import { confirmer } from '@/src/ui/confirmer';
import GameButton from '@/src/ui/GameButton';
import GaugeBar from '@/src/ui/GaugeBar';
import { champStyle } from '@/src/ui/SearchField';
import { useToast } from '@/src/ui/toast/ToastProvider';
import { colors, fonts, radius, spacing } from '@/src/ui/tokens';
import { Chargement, Vide } from '@/src/ui/Vide';
import Vignette from '@/src/ui/Vignette';

const visuel = (nom: string) => mediaUrl(`/img/guilde/${nom}.png`);

/**
 * Le bastion — port de `guildePage/Bastion.jsx`. Le lieu à gauche, ce que JE peux faire à droite :
 * les dons et les bons doivent être atteignables sans défiler au-delà de l'illustration.
 */
export default function Bastion() {
  const dispatch = useAppDispatch();
  const toast = useToast();
  const [etat, setEtat] = useState<Complet | null>(null);
  const [occupe, setOccupe] = useState(false);

  const charger = useCallback(
    () => chantierApi.etat().then(setEtat).catch(() => toast.error('Le bastion est inaccessible.')),
    [toast],
  );

  useEffect(() => {
    charger();
    const abonnement = AppState.addEventListener('change', (etatApp) => {
      if (etatApp === 'active') charger();
    });
    return () => abonnement.remove();
  }, [charger]);

  const agir = async (appel: () => Promise<Complet>, succes?: string) => {
    if (occupe) return;
    setOccupe(true);
    try {
      const frais = await appel();
      setEtat(frais);
      const message = frais.message ?? succes;
      if (message) toast.success(message);
      dispatch(updateJoueurState({ needRefresh: true, ...(frais.money !== undefined ? { money: frais.money } : {}) }));
    } catch (erreur) {
      toast.error(messageErreur(erreur, "L'opération n'a pas abouti."));
      await charger();
    } finally {
      setOccupe(false);
    }
  };

  if (!etat) return <Chargement />;

  const { bastion, bons } = etat;
  const droits = bastion.droits.filter((droit) => droit.reclameLe === null);
  const projet = bastion.projet;
  const courante = projet?.etapes.find((etape) => etape.etat === 'courante');
  const besoinDeBons = courante?.besoins.some((b) => b.type === 'bons' && b.restant > 0);

  const recompenses = droits.map((droit) => (
    <View key={droit.id} style={styles.droit}>
      <Text style={styles.texte}>
        Récompense de « {droit.libelle} » : {libelleRecompense(droit.recompense)}
      </Text>
      <GameButton variant="solid" style={styles.petit} disabled={occupe} onPress={() => agir(() => chantierApi.reclamer(droit.id), 'Récompense reçue.')}>
        Recevoir
      </GameButton>
    </View>
  ));

  if (!bastion.membre) {
    return (
      <ScrollView contentContainerStyle={styles.contenu}>
        {recompenses}
        <Vide>Rejoignez une guilde pour participer à un chantier.</Vide>
      </ScrollView>
    );
  }

  return (
    <View style={styles.corps}>
      <ScrollView style={styles.gauche} contentContainerStyle={styles.contenu}>
        {!bastion.ouvert && <Text style={styles.note}>Les chantiers sont fermés pour le moment. Un bon accepté se remet quand même.</Text>}
        {projet ? (
          <>
            <Image source={{ uri: visuel(projet.visuel) }} style={styles.scene} contentFit="cover" accessibilityLabel={projet.nom} />
            <Text style={styles.nom}>{projet.nom}</Text>
            {!!projet.prochaine && (
              <Text style={styles.texte}>
                Prochaine étape : {projet.prochaine.nom}. {projet.prochaine.resultat}
              </Text>
            )}
            <View style={styles.etapes}>
              {projet.etapes.map((etape) => (
                <View key={etape.position} style={[styles.etape, etape.etat === 'courante' && styles.etapeCourante, etape.etat === 'achevee' && styles.etapeAchevee]}>
                  <Text style={[styles.note, etape.etat === 'courante' && styles.or, etape.etat === 'achevee' && styles.rempli]} numberOfLines={1}>
                    {etape.nom}
                  </Text>
                </View>
              ))}
            </View>
          </>
        ) : (
          <>
            <Text style={styles.titre}>Choisir un chantier</Text>
            {(bastion.propositions ?? []).length === 0 && <Vide>Tout ce qui pouvait être bâti l’est.</Vide>}
            {!bastion.peutLancer && <Text style={styles.note}>Le baron et les officiers choisissent le prochain chantier.</Text>}
            {(bastion.propositions ?? []).map((chantier) => (
              <View key={chantier.code} style={styles.bloc}>
                <Image source={{ uri: visuel(chantier.visuel) }} style={styles.miniature} contentFit="cover" />
                <Text style={styles.nom}>{chantier.nom}</Text>
                <Text style={styles.texte}>{chantier.description}</Text>
                {bastion.peutLancer && (
                  <GameButton
                    variant="solid"
                    disabled={occupe || !chantier.lancable || !bastion.ouvert}
                    onPress={() =>
                      confirmer(`Ouvrir « ${chantier.nom} » ?`, 'Toute la guilde y travaillera jusqu’à son achèvement.', () => agir(() => chantierApi.lancer(chantier.code), 'Chantier ouvert.'), {
                        libelle: 'Ouvrir',
                      })
                    }>
                    {chantier.lancable ? 'Ouvrir ce chantier' : `Après « ${chantier.prerequis} »`}
                  </GameButton>
                )}
              </View>
            ))}
          </>
        )}
        {(bastion.acheves ?? []).length > 0 && (
          <Text style={styles.note}>Déjà bâti : {(bastion.acheves ?? []).map((c) => c.nom).join(', ')}.</Text>
        )}
        <Text style={styles.titre}>Chronique</Text>
        {(bastion.chronique ?? []).map((ligne) => (
          <View key={ligne.id}>
            <Text style={styles.texte}>{ligne.texte}</Text>
            <Text style={styles.note}>{dateCourte(ligne.creeLe)}</Text>
          </View>
        ))}
        <Chip
          label={bastion.notificationsMasquees ? 'Nouvelles masquées' : 'Me prévenir des étapes'}
          actif={!bastion.notificationsMasquees}
          disabled={occupe}
          onPress={() => agir(() => chantierApi.notifications(!!bastion.notificationsMasquees))}
        />
      </ScrollView>

      <ScrollView style={styles.droite} contentContainerStyle={styles.contenu} keyboardShouldPersistTaps="handled" automaticallyAdjustKeyboardInsets>
        {recompenses}
        {!!courante && (
          <View style={styles.bloc}>
            <Text style={styles.titre}>Ce qu’il nous manque</Text>
            {courante.besoins.map((besoin) => (
              <LigneBesoin key={besoin.code} besoin={besoin} occupe={occupe} onDonner={(quantite) => agir(() => chantierApi.contribuer(besoin.code, quantite))} />
            ))}
            <Text style={styles.note}>
              Un don est définitif. Qui a contribué reçoit {libelleRecompense(projet!.recompense)} à l’achèvement, même s’il n’est plus là.
            </Text>
            {bastion.peutLancer && projet!.annulable && (
              <GameButton variant="ghost" disabled={occupe} onPress={() => confirmer('Refermer ce chantier ?', 'Personne n’y a encore contribué.', () => agir(chantierApi.annuler, 'Chantier refermé.'), { destructif: true, libelle: 'Refermer' })}>
                Refermer ce chantier
              </GameButton>
            )}
          </View>
        )}
        {!!bons && (
          <View style={styles.bloc}>
            <Text style={styles.titre}>Ce que je peux faire</Text>
            {bons.actif ? (
              <>
                <Text style={styles.fort}>{bons.actif.nom}</Text>
                <Text style={styles.texte}>{bons.actif.description}</Text>
                <GaugeBar variant="xp" label={bons.actif.unite} value={bons.actif.valeur} max={bons.actif.seuil} />
                <View style={styles.rangee}>
                  <GameButton variant="solid" style={styles.remplir} disabled={occupe || !bons.actif.pret || bons.quota.restants === 0} onPress={() => agir(chantierApi.remettreBon)}>
                    Remettre
                  </GameButton>
                  <GameButton
                    variant="ghost"
                    style={styles.remplir}
                    disabled={occupe}
                    onPress={() => confirmer('Abandonner ce bon ?', 'Sa progression sera perdue.', () => agir(chantierApi.abandonnerBon, 'Bon abandonné.'), { destructif: true, libelle: 'Abandonner' })}>
                    Abandonner
                  </GameButton>
                </View>
              </>
            ) : besoinDeBons ? (
              bons.propositions.map((bon) => (
                <View key={bon.code} style={styles.bon}>
                  <View style={styles.remplir}>
                    <Text style={styles.fort}>{bon.nom}</Text>
                    <Text style={styles.note}>{bon.description} Rien n’est consommé.</Text>
                  </View>
                  <GameButton style={styles.petit} disabled={occupe} onPress={() => agir(() => chantierApi.accepterBon(bon.code), `Bon « ${bon.nom} » accepté.`)}>
                    Accepter
                  </GameButton>
                </View>
              ))
            ) : (
              <Text style={styles.note}>L’étape en cours n’a pas besoin de bons de service.</Text>
            )}
            <Text style={styles.note}>
              {bons.quota.restants} à remettre cette semaine, sur {bons.quota.max}. Remis à neuf le {dateCourte(bons.quota.reset)}.
            </Text>
          </View>
        )}
      </ScrollView>
    </View>
  );
}

function LigneBesoin({ besoin, occupe, onDonner }: { besoin: Besoin; occupe: boolean; onDonner: (quantite: number) => void }) {
  const [saisie, setSaisie] = useState('');
  const max = Math.min(besoin.restant, besoin.disponible ?? 0);
  const quantite = saisie === '' ? max : Number(saisie);

  return (
    <View style={styles.besoin}>
      <View style={styles.rangee}>
        {!!besoin.item && (
          <Vignette src={imageItem({ type: besoin.item.type as never, image: besoin.item.image.icone, position: besoin.item.image.position })} initiale={besoin.libelle} taille="sm" />
        )}
        <View style={styles.remplir}>
          <GaugeBar variant="xp" label={besoin.libelle} value={besoin.fourni} max={besoin.requis} />
        </View>
      </View>
      {besoin.type !== 'bons' && besoin.restant > 0 && (
        <View style={styles.rangee}>
          <TextInput
            value={saisie}
            onChangeText={(texte) => setSaisie(texte.replace(/[^0-9]/g, ''))}
            placeholder={String(max)}
            placeholderTextColor={colors.textDim3}
            keyboardType="numbers-and-punctuation"
            returnKeyType="done"
            editable={!occupe && max > 0}
            style={styles.saisie}
            accessibilityLabel={`Quantité de ${besoin.libelle}`}
          />
          <Text style={[styles.note, styles.remplir]}>Vous en avez {nombre(besoin.disponible)}.</Text>
          <GameButton
            variant="solid"
            style={styles.petit}
            disabled={occupe || max === 0 || quantite < 1}
            onPress={() =>
              confirmer(`Donner ${nombre(quantite)} × ${besoin.libelle} ?`, 'Ce don est définitif.', () => {
                setSaisie('');
                onDonner(quantite);
              }, { libelle: 'Donner' })
            }>
            Donner
          </GameButton>
        </View>
      )}
      {besoin.type === 'bons' && besoin.restant > 0 && <Text style={styles.note}>Se remplit par les bons de service.</Text>}
    </View>
  );
}

const styles = StyleSheet.create({
  corps: { flex: 1, flexDirection: 'row' },
  gauche: { flex: 1, borderRightWidth: 1, borderRightColor: colors.goldDivider },
  droite: { flex: 1.05 },
  contenu: { padding: spacing.md, gap: spacing.sm + 2 },
  scene: { width: '100%', aspectRatio: 960 / 440, borderRadius: radius.card },
  miniature: { width: '100%', aspectRatio: 960 / 320, borderRadius: radius.slot },
  nom: { fontFamily: fonts.title, fontSize: 16, color: colors.gold },
  titre: { fontFamily: fonts.title, fontSize: 14, color: colors.gold },
  texte: { fontFamily: fonts.body, fontSize: 12.5, lineHeight: 18, color: colors.textDim },
  note: { fontFamily: fonts.body, fontSize: 11.5, lineHeight: 16, color: colors.textFaint },
  fort: { fontFamily: fonts.bodyBold, fontSize: 13, color: colors.text },
  or: { color: colors.gold },
  rempli: { color: colors.success },
  etapes: { flexDirection: 'row', gap: spacing.xs },
  etape: { flex: 1, alignItems: 'center', padding: 6, borderRadius: radius.slot, backgroundColor: colors.rowBg },
  etapeCourante: { backgroundColor: colors.goldSofter },
  etapeAchevee: { backgroundColor: colors.successBg },
  bloc: { gap: spacing.sm, padding: spacing.md, borderRadius: radius.card, borderWidth: 1, borderColor: colors.goldCardBorder, backgroundColor: colors.panelInner },
  besoin: { gap: spacing.sm, padding: spacing.sm, borderRadius: radius.slot, backgroundColor: colors.rowBg },
  rangee: { flexDirection: 'row', alignItems: 'center', gap: spacing.sm },
  remplir: { flex: 1, minWidth: 0 },
  saisie: { ...champStyle, width: 80, minHeight: 40 },
  petit: { minHeight: 40, paddingHorizontal: 14 },
  bon: { flexDirection: 'row', alignItems: 'center', gap: spacing.sm, padding: spacing.sm, borderRadius: radius.slot, backgroundColor: colors.rowBg },
  droit: { gap: spacing.sm, padding: spacing.md, borderRadius: radius.card, borderWidth: 1, borderColor: colors.levelBorder, backgroundColor: colors.levelSoftBg },
});
