# Aide Dolisoft

« Aide Dolisoft » est **RustDesk** (https://github.com/rustdesk/rustdesk, licence AGPL-3.0) renommé et préréglé pour l'aide à distance des clients de Dolisoft NG.

## Ce qui change par rapport à RustDesk

- `aide/appliquer.py` (appliqué avant la construction) :
  - la clé publique du « client personnalisé » est celle de Dolisoft : seul `aide/custom.txt`, signé par Dolisoft, est accepté ;
  - nom affiché « Aide Dolisoft » ;
  - icône de Dolisoft.
- `aide/custom.txt` (placé à côté de l'exécutable) impose les réglages, lisibles dans `aide/reglages.json` :
  - mot de passe d'une fois seulement, en chiffres, 8 chiffres ;
  - entrée avec ce mot de passe, sans clic « Accepter » ;
  - pas de mise à jour automatique ;
  - réglages de sécurité, de réseau et de serveur cachés ;
  - serveurs publics de RustDesk.
- `.github/workflows/aide-dolisoft.yml` : construction Windows 64 bits (tirée de `flutter-build.yml`).

Tout le reste est le code de RustDesk, sans changement. La licence AGPL-3.0 s'applique à ce dépôt.
