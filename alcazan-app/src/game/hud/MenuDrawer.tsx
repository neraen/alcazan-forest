import { Image, type ImageSource } from 'expo-image';
import { useRouter } from 'expo-router';
import { useState } from 'react';
import { Alert, Pressable, ScrollView, StyleSheet, Switch, Text, useWindowDimensions, View } from 'react-native';
import Animated, { FadeIn, FadeOut, SlideInRight, SlideOutRight } from 'react-native-reanimated';
import { useSafeAreaInsets } from 'react-native-safe-area-context';

import { useAuth } from '@/src/core/AuthContext';
import { definirPreference, usePreference } from '@/src/core/preferences';
import { colors, fonts, radius, spacing } from '@/src/ui/tokens';

type Entree = { label: string; icone: ImageSource; route: string; description?: string };

// Même collection et même organisation que le web. Assets embarqués : le menu ne dépend
// pas du serveur de médias. Les trois raccourcis restent visibles dans chaque rubrique.
const RAPIDES: Entree[] = [
  { label: 'Inventaire', icone: require('../../../assets/images/menu-fantasy-v1/inventaire.png'), route: '/(jeu)/inventaire' },
  { label: 'Quêtes', icone: require('../../../assets/images/menu-fantasy-v1/quetes.png'), route: '/(jeu)/quetes' },
  { label: 'Sorts', icone: require('../../../assets/images/menu-fantasy-v1/sorts.png'), route: '/(jeu)/sorts' },
];
const RUBRIQUES: { label: string; titre: string; entrees: Entree[] }[] = [
  { label: 'Personnage', titre: 'Personnage', entrees: [
    { label: 'Profil', icone: require('../../../assets/images/menu-fantasy-v1/profil.png'), route: '/(jeu)/profil' },
    { label: 'Exploits', icone: require('../../../assets/images/menu-fantasy-v1/exploits.png'), route: '/(jeu)/exploits' },
  ] },
  { label: 'Aventure', titre: 'Aventure', entrees: [
    { label: 'Carte', icone: require('../../../assets/images/menu-fantasy-v1/carte.png'), route: '/(jeu)/carte' },
    { label: 'Journal', icone: require('../../../assets/images/menu-fantasy-v1/journal.png'), route: '/(jeu)/journal' },
  ] },
  { label: 'Royaume', titre: 'Vie du royaume', entrees: [
    { label: 'Artisanat', icone: require('../../../assets/images/menu-fantasy-v1/artisanat.png'), route: '/(jeu)/artisanat' },
    { label: 'Établi', icone: require('../../../assets/images/menu-fantasy-v1/etabli.png'), route: '/(jeu)/etabli' },
    { label: 'Marché', description: 'Hôtel des ventes', icone: require('../../../assets/images/menu-fantasy-v1/marche.png'), route: '/(jeu)/hotel' },
    { label: 'Banque', icone: require('../../../assets/images/menu-fantasy-v1/banque.png'), route: '/(jeu)/banque' },
    { label: 'Guilde', icone: require('../../../assets/images/menu-fantasy-v1/guilde.png'), route: '/(jeu)/guilde' },
    { label: 'Classement', icone: require('../../../assets/images/menu-fantasy-v1/classement.png'), route: '/(jeu)/classement' },
  ] },
];

export default function MenuDrawer({ zone, onClose }: { zone?: string; onClose: () => void }) {
  const router = useRouter();
  const { seDeconnecter } = useAuth();
  const insets = useSafeAreaInsets();
  const { width, height } = useWindowDimensions();
  const croixActive = usePreference('croixDirectionnelle');
  const [rubrique, setRubrique] = useState(0);
  const compact = height < 430;
  const largeur = Math.min(width, 450 + insets.right);
  const largeurTuile = (largeur - spacing.lg * 2 - insets.right - spacing.sm * 2 - 2) / 3;

  const ouvrir = (entree: Entree) => {
    onClose();
    if (entree.route !== '/(jeu)/carte') router.push(entree.route as never);
  };
  const demanderDeconnexion = () =>
    Alert.alert('Se déconnecter ?', 'Il faudra saisir à nouveau vos identifiants.', [
      { text: 'Annuler', style: 'cancel' },
      { text: 'Se déconnecter', style: 'destructive', onPress: () => seDeconnecter() },
    ]);
  const tuile = (entree: Entree, rapide = false) => (
    <Pressable
      key={entree.label}
      onPress={() => ouvrir(entree)}
      accessibilityRole="button"
      accessibilityLabel={entree.description ?? entree.label}
      style={({ pressed }) => [styles.tuile, { width: largeurTuile }, compact && styles.tuileCompacte,
        rapide && styles.rapide, pressed && styles.tuilePressee]}>
      <Image source={entree.icone} style={[styles.icone, compact && styles.iconeCompacte]} contentFit="contain" accessible={false} />
      <Text style={styles.label}>{entree.label}</Text>
    </Pressable>
  );

  return (
    <View style={StyleSheet.absoluteFill} accessibilityViewIsModal onAccessibilityEscape={onClose}>
      <Animated.View entering={FadeIn.duration(140)} exiting={FadeOut.duration(140)} style={StyleSheet.absoluteFill}>
        <Pressable style={styles.backdrop} onPress={onClose} accessibilityLabel="Fermer le menu" accessibilityRole="button" />
      </Animated.View>
      <Animated.View
        entering={SlideInRight.duration(180)} exiting={SlideOutRight.duration(160)}
        style={[styles.panneau, compact && styles.panneauCompact, {
          width: largeur,
          paddingRight: spacing.lg + insets.right,
          paddingTop: Math.max(insets.top, spacing.sm),
          paddingBottom: Math.max(insets.bottom, spacing.sm),
        }]}>
        <View style={styles.entete}>
          <View style={styles.titres}>
            <Text style={styles.titre}>Carnet d’aventure</Text>
            {!!zone && <Text style={styles.zone} numberOfLines={1}>{zone}</Text>}
          </View>
          <Pressable onPress={onClose} style={styles.fermer} accessibilityRole="button" accessibilityLabel="Fermer le menu">
            <Text style={styles.fermerLabel}>✕</Text>
          </Pressable>
        </View>
        <View style={styles.grille}>{RAPIDES.map(entree => tuile(entree, true))}</View>
        <View style={styles.onglets} accessibilityRole="tablist">
          {RUBRIQUES.map((item, index) => (
            <Pressable key={item.label} onPress={() => setRubrique(index)} accessibilityRole="tab"
              accessibilityLabel={item.titre} accessibilityState={{ selected: rubrique === index }}
              style={[styles.onglet, rubrique === index && styles.ongletActif]}>
              <Text style={[styles.ongletLabel, rubrique === index && styles.ongletLabelActif]}>{item.label}</Text>
            </Pressable>
          ))}
        </View>
        <ScrollView key={rubrique} style={styles.contenu} contentContainerStyle={styles.grille} showsVerticalScrollIndicator>
          {RUBRIQUES[rubrique].entrees.map(entree => tuile(entree))}
        </ScrollView>
        <View style={styles.pied}>
          <View style={styles.reglage}>
            <Text style={styles.reglageLabel}>Croix directionnelle</Text>
            <Switch value={croixActive} accessibilityLabel="Croix directionnelle"
              onValueChange={valeur => definirPreference('croixDirectionnelle', valeur)}
              trackColor={{ false: colors.track, true: colors.goldHalf }}
              thumbColor={croixActive ? colors.gold : colors.textMute} ios_backgroundColor={colors.track} />
          </View>
          <Pressable onPress={demanderDeconnexion} accessibilityRole="button"
            style={({ pressed }) => [styles.deconnexion, pressed && styles.deconnexionPressee]}>
            <Text style={styles.deconnexionLabel}>Déconnexion</Text>
          </Pressable>
        </View>
      </Animated.View>
    </View>
  );
}

const styles = StyleSheet.create({
  backdrop: { flex: 1, backgroundColor: colors.scrim },
  panneau: {
    position: 'absolute', top: 0, bottom: 0, right: 0,
    paddingLeft: spacing.lg, gap: spacing.md,
    backgroundColor: colors.panelSolid, borderLeftWidth: 1, borderLeftColor: colors.goldSoft,
  },
  panneauCompact: { gap: spacing.xs },
  entete: { flexDirection: 'row', alignItems: 'center', gap: spacing.md },
  titres: { flex: 1 },
  titre: { fontFamily: fonts.title, fontSize: 15, color: colors.goldPale, letterSpacing: 1 },
  zone: { fontFamily: fonts.body, fontSize: 11, color: colors.textFaint },
  fermer: { width: 44, height: 44, alignItems: 'center', justifyContent: 'center' },
  fermerLabel: { color: colors.gold, fontSize: 18 },
  grille: { flexDirection: 'row', flexWrap: 'wrap', gap: spacing.sm },
  tuile: {
    minHeight: 86, alignItems: 'center', justifyContent: 'center', gap: 2,
    paddingHorizontal: spacing.xs, paddingVertical: spacing.xs,
    borderRadius: radius.bar, borderWidth: 1, borderColor: 'transparent', backgroundColor: colors.panelInner,
  },
  tuileCompacte: { minHeight: 66 },
  rapide: { borderColor: colors.goldFieldBorder },
  tuilePressee: { borderColor: colors.gold, backgroundColor: colors.goldSofter },
  icone: { width: 48, height: 48 },
  iconeCompacte: { width: 36, height: 36 },
  label: { fontFamily: fonts.bodyBold, fontSize: 12, color: colors.text, textAlign: 'center' },
  onglets: { flexDirection: 'row', borderBottomWidth: 1, borderBottomColor: colors.goldCardBorder },
  onglet: { flex: 1, minHeight: 44, justifyContent: 'center', alignItems: 'center', borderBottomWidth: 2, borderBottomColor: 'transparent' },
  ongletActif: { borderBottomColor: colors.gold },
  ongletLabel: { fontFamily: fonts.bodyBold, fontSize: 12, color: colors.textFaint },
  ongletLabelActif: { color: colors.goldPale },
  contenu: { flex: 1 },
  pied: { flexDirection: 'row', flexWrap: 'wrap', alignItems: 'center', gap: spacing.xs, borderTopWidth: 1, borderTopColor: colors.goldCardBorder },
  reglage: { flexGrow: 1, flexDirection: 'row', alignItems: 'center', justifyContent: 'space-between', minHeight: 44, gap: spacing.xs },
  reglageLabel: { fontFamily: fonts.body, fontSize: 11, color: colors.textMute },
  deconnexion: { minHeight: 44, justifyContent: 'center', paddingHorizontal: spacing.sm, borderRadius: radius.bar },
  deconnexionPressee: { backgroundColor: colors.dangerBgHover },
  deconnexionLabel: { fontFamily: fonts.body, fontSize: 11, color: colors.textFaint },
});
