import { useEffect, useState } from 'react';
import { StyleSheet, Text, View } from 'react-native';

import type { TypeItem } from '@/src/core/api/boutique';
import * as hotelApi from '@/src/core/api/hotelVente';
import type { Statistiques } from '@/src/core/api/hotelVente';
import { dateCourte, prixUnite } from '@/src/core/domain/progression';
import { pluriel } from '@/src/core/domain/texte';
import { colors, fonts, radius, spacing } from '@/src/ui/tokens';

/**
 * Prix OBSERVÉS — port de `hotelVenteModal/PrixObserves.jsx`. Ventes conclues seulement ; sous le
 * seuil de données, aucun prix et surtout pas zéro. Le prix demandé est une ligne à part.
 */
export default function PrixObserves({
  type,
  itemId,
  prixUnitaire,
  sujet = 'Votre prix',
}: {
  type: TypeItem;
  itemId: number;
  prixUnitaire?: number | null;
  sujet?: string;
}) {
  const [stats, setStats] = useState<Statistiques | null>(null);
  const [ferme, setFerme] = useState(false);

  useEffect(() => {
    let actif = true;
    setStats(null);
    setFerme(false);
    hotelApi
      .statistiques(type, itemId)
      .then((donnees) => actif && setStats(donnees))
      .catch(() => actif && setFerme(true));
    return () => {
      actif = false;
    };
  }, [type, itemId]);

  if (ferme) return null;
  if (!stats) return <Text style={styles.note}>Lecture des ventes…</Text>;

  const reference = stats.fenetres.find((f) => f.suffisant);
  const ecart =
    reference?.moyenne && prixUnitaire && prixUnitaire > 0
      ? Math.round((prixUnitaire / reference.moyenne - 1) * 100)
      : null;
  const unites = stats.courbe.map((jour) => jour.unites);
  const max = Math.max(1, ...unites);

  return (
    <View style={styles.bloc}>
      <Text style={styles.titre}>Prix observés, à l’unité</Text>
      <View style={styles.rangee}>
        {stats.fenetres.map((fenetre) => (
          <View key={fenetre.jours} style={styles.fenetre}>
            <Text style={styles.note}>{fenetre.jours} derniers jours</Text>
            {fenetre.suffisant ? (
              <>
                <Text style={styles.moyenne}>{prixUnite(fenetre.moyenne)}</Text>
                <Text style={styles.note}>médiane {prixUnite(fenetre.mediane)}</Text>
              </>
            ) : (
              <Text style={styles.note}>Pas assez de ventes pour estimer un prix.</Text>
            )}
            <Text style={styles.note}>
              {pluriel(fenetre.ventes, 'vente')}, {pluriel(fenetre.unites, 'unité')}
              {fenetre.exclues > 0 ? `, ${fenetre.exclues} écartée(s)` : ''}
            </Text>
          </View>
        ))}
      </View>
      {unites.some((n) => n > 0) && (
        <View style={styles.courbe} accessibilityLabel="Unités vendues par jour sur trente jours">
          {unites.map((n, i) => (
            <View key={i} style={[styles.barre, { height: n > 0 ? Math.max(2, (n / max) * 26) : 1 }]} />
          ))}
        </View>
      )}
      {stats.variation !== null && (
        <Text style={styles.note}>
          Sept jours : {stats.variation > 0 ? '+' : ''}
          {String(stats.variation).replace('.', ',')} % face aux sept précédents.
        </Text>
      )}
      {ecart !== null && (
        <Text style={styles.compare}>
          {Math.abs(ecart) < 5
            ? `${sujet} est proche de ce qui se vend.`
            : `${sujet} est ${Math.abs(ecart)} % ${ecart > 0 ? 'au-dessus de' : 'sous'} la moyenne observée.`}
        </Text>
      )}
      <Text style={styles.note}>
        {stats.plusBasDemande ? `Moins cher demandé : ${prixUnite(stats.plusBasDemande.unitaire)} l’unité (lot de ${stats.plusBasDemande.quantite}).` : 'Aucun lot en vente.'} Ventes
        jusqu’au {dateCourte(stats.genereLe)}.
      </Text>
    </View>
  );
}

const styles = StyleSheet.create({
  bloc: { gap: spacing.xs + 2, padding: spacing.sm + 2, borderRadius: radius.card, borderWidth: 1, borderColor: colors.goldCardBorder, backgroundColor: colors.panelInner },
  titre: { fontFamily: fonts.title, fontSize: 12.5, color: colors.gold },
  rangee: { flexDirection: 'row', gap: spacing.md },
  fenetre: { flex: 1, gap: 1 },
  moyenne: { fontFamily: fonts.bodyBold, fontSize: 15, color: colors.text },
  note: { fontFamily: fonts.body, fontSize: 11, lineHeight: 15, color: colors.textFaint },
  compare: { fontFamily: fonts.bodyBold, fontSize: 12, color: colors.goldHover },
  courbe: { flexDirection: 'row', alignItems: 'flex-end', gap: 1, height: 26 },
  barre: { flex: 1, backgroundColor: colors.gold, opacity: 0.8 },
});
