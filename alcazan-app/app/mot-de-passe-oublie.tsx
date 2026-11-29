import { LinearGradient } from 'expo-linear-gradient';
import { useRouter } from 'expo-router';
import { useState } from 'react';
import {
  KeyboardAvoidingView,
  Platform,
  Pressable,
  ScrollView,
  StyleSheet,
  Text,
  TextInput,
} from 'react-native';

import { demanderReinitialisation } from '@/src/core/auth';
import GameButton from '@/src/ui/GameButton';
import Panel from '@/src/ui/Panel';
import { colors, fonts, radius, spacing } from '@/src/ui/tokens';

/**
 * Mot de passe oublié — port de `pages/comptePage/OubliPage`. Le lien reçu s'ouvre dans le
 * NAVIGATEUR : le choix du mot de passe n'est pas porté dans l'application, qui n'a pas de
 * lien universel. La réponse est la même que l'adresse existe ou non.
 */
export default function MotDePasseOublieScreen() {
  const router = useRouter();
  const [email, setEmail] = useState('');
  const [message, setMessage] = useState('');
  const [erreur, setErreur] = useState('');
  const [enCours, setEnCours] = useState(false);

  const valider = async () => {
    setEnCours(true);
    setErreur('');
    try {
      setMessage(await demanderReinitialisation(email.trim()));
    } catch {
      setErreur("La demande n'a pas pu partir. Réessayez dans un instant.");
    } finally {
      setEnCours(false);
    }
  };

  return (
    <LinearGradient colors={[colors.bgTop, colors.bgBottom]} style={styles.page}>
      <KeyboardAvoidingView
        behavior={Platform.OS === 'ios' ? 'padding' : undefined}
        style={styles.page}>
        <ScrollView contentContainerStyle={styles.scroll} keyboardShouldPersistTaps="handled">
          <Panel style={styles.card}>
            <Text style={styles.title}>Mot de passe oublié</Text>
            {message ? (
              <Text style={styles.texte}>
                {message} Il est valable une heure et s'ouvre dans votre navigateur.
              </Text>
            ) : (
              <>
                <TextInput
                  value={email}
                  onChangeText={setEmail}
                  autoCapitalize="none"
                  autoCorrect={false}
                  keyboardType="email-address"
                  textContentType="username"
                  accessibilityLabel="Adresse email"
                  placeholder="vous@exemple.fr"
                  placeholderTextColor={colors.textDim3}
                  style={styles.input}
                  onSubmitEditing={valider}
                  returnKeyType="send"
                />
                {!!erreur && <Text style={styles.erreur}>{erreur}</Text>}
                <GameButton variant="solid" onPress={valider} loading={enCours} disabled={!email}>
                  Recevoir un lien
                </GameButton>
              </>
            )}
            <Pressable onPress={() => router.replace('/connexion')} style={styles.lien}>
              <Text style={styles.lienLabel}>Retour à la connexion</Text>
            </Pressable>
          </Panel>
        </ScrollView>
      </KeyboardAvoidingView>
    </LinearGradient>
  );
}

const styles = StyleSheet.create({
  page: { flex: 1 },
  scroll: { flexGrow: 1, justifyContent: 'center', padding: spacing.md },
  card: { width: '100%', maxWidth: 460, alignSelf: 'center', gap: spacing.md },
  title: {
    fontFamily: fonts.title,
    fontSize: 20,
    color: colors.gold,
    letterSpacing: 1.5,
    textTransform: 'uppercase',
    textAlign: 'center',
  },
  texte: { fontFamily: fonts.body, fontSize: 14, lineHeight: 21, color: colors.textDim },
  input: {
    minHeight: 44,
    paddingHorizontal: spacing.md,
    borderRadius: radius.slot,
    borderWidth: 1,
    borderColor: colors.goldFieldBorder,
    backgroundColor: colors.panelInner,
    color: colors.text,
    fontFamily: fonts.body,
    fontSize: 15,
  },
  erreur: { fontFamily: fonts.body, fontSize: 13, color: colors.dangerText },
  lien: { alignSelf: 'center', paddingVertical: spacing.sm },
  lienLabel: { fontFamily: fonts.bodyBold, fontSize: 13, color: colors.textDim },
});
