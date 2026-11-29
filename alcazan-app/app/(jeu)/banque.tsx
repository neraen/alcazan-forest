import { useRouter } from 'expo-router';

import { mediaUrl } from '@/src/core/media';
import Comptoir from '@/src/game/banque/Comptoir';
import ModalShell from '@/src/ui/ModalShell';

/** La banque depuis le menu : on n'y retourne pas à pied à chaque retrait. */
export default function BanqueScreen() {
  const router = useRouter();
  return (
    <ModalShell
      iconSrc={mediaUrl('/img/icons/coin.png')}
      title="Banque des Racines"
      subtitle="Maître Octave Grippe-Sou, directeur autoproclamé"
      onClose={() => router.back()}>
      <Comptoir />
    </ModalShell>
  );
}
