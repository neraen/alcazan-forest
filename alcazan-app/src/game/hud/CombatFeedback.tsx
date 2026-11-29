import { useFocusEffect } from 'expo-router';
import { useCallback, useEffect, useState } from 'react';
import { StyleSheet, Text, View, useWindowDimensions } from 'react-native';
import Animated, { Easing, interpolate, useAnimatedStyle, useReducedMotion, useSharedValue, withTiming } from 'react-native-reanimated';
import { useSafeAreaInsets } from 'react-native-safe-area-context';

import { colors, fonts, spacing } from '@/src/ui/tokens';
import { CombatFeedbackData, ecouterCombat } from './combatEvents';

function Chiffres({ resultat, compact }: { resultat: CombatFeedbackData; compact: boolean }) {
  const temps = useSharedValue(0);
  const mouvementReduit = useReducedMotion();
  useEffect(() => {
    temps.value = withTiming(1, { duration: 1900, easing: Easing.linear });
  }, [temps]);
  const animation = useAnimatedStyle(() => mouvementReduit ? {} : {
    opacity: interpolate(temps.value, [0, .15, .75, 1], [0, 1, 1, 0]),
    transform: [
      { translateY: interpolate(temps.value, [0, .15, .35, 1], [8, -8, -15, -55]) },
      { scale: interpolate(temps.value, [0, .15, .35, 1], [.8, 1.06, 1, 1]) },
    ],
  });
  return <Animated.View style={[styles.chiffres, animation]} accessible accessibilityLiveRegion="polite"
    accessibilityLabel={`${resultat.critique ? 'Coup critique ! ' : ''}${resultat.valeur} ${resultat.soin ? 'points de vie soignés' : 'dégâts infligés'}, ${resultat.xp} XP gagnée`}>
    {resultat.critique && <Text style={styles.xp}>Coup critique !</Text>}
    <Text style={[styles.valeur, compact && styles.compact, resultat.soin && styles.soin]}>
      {resultat.soin ? '+' : '−'}{resultat.valeur.toLocaleString('fr-FR')} <Text style={styles.unite}>PV</Text>
    </Text>
    {resultat.xp > 0 && <Text style={styles.xp}>+{resultat.xp.toLocaleString('fr-FR')} XP</Text>}
  </Animated.View>;
}

/** Calque tactile transparent : aucune place prise dans la carte, aucun bilan permanent. */
export default function CombatFeedback() {
  const [resultat, setResultat] = useState<CombatFeedbackData | null>(null);
  const insets = useSafeAreaInsets();
  const { height } = useWindowDimensions();
  useFocusEffect(useCallback(() => {
    let minuteur: ReturnType<typeof setTimeout> | undefined;
    const arreter = ecouterCombat((donnees) => {
      clearTimeout(minuteur);
      setResultat(donnees);
      minuteur = setTimeout(() => setResultat(null), 1900);
    });
    return () => { arreter(); clearTimeout(minuteur); setResultat(null); };
  }, []));
  if (!resultat) return null;
  return <View pointerEvents="none" style={[styles.host, {
    bottom: Math.max(insets.bottom, spacing.sm) + 96,
    left: insets.left + spacing.sm,
    right: insets.right + spacing.sm,
  }]}>
    <Chiffres key={resultat.id} resultat={resultat} compact={height < 450}/>
  </View>;
}

const styles = StyleSheet.create({
  host: { position: 'absolute', alignItems: 'center' },
  chiffres: { alignItems: 'center', gap: 2 },
  valeur: { fontFamily: fonts.bodyBold, fontSize: 44, color: colors.goldPale,
    textShadowColor: colors.ink, textShadowRadius: 6, textShadowOffset: { width: 0, height: 2 } },
  compact: { fontSize: 36 },
  unite: { fontSize: 16 },
  soin: { color: colors.success },
  xp: { fontFamily: fonts.bodyBold, fontSize: 20, color: colors.gold,
    textShadowColor: colors.ink, textShadowRadius: 6, textShadowOffset: { width: 0, height: 2 } },
});
