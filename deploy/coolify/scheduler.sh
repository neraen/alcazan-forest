#!/bin/sh
sleep 30
# Seul chemin de retour des monstres tués (doc §23) : boucle à part, la principale est à la
# minute et le délai par défaut est de 30 s.
(while true; do
    php bin/console app:monstres:repop
    sleep 5
done) &
minutes=0
while true; do
    php bin/console app:echanges:expirer
    php bin/console app:hdv:expirer
    if [ "$((minutes % 15))" = 0 ]; then
        php bin/console app:banque:regler
        php bin/console app:hdv:statistiques
    fi
    if [ "$((minutes % 60))" = 0 ]; then
        php bin/console app:regen-points
        php bin/console app:pacte:cadeaux
        php bin/console app:comptes:purger
        php bin/console app:journal:purger
        php bin/console app:hdv:statistiques --purger
    fi
    minutes=$((minutes + 1))
    sleep 60
done
