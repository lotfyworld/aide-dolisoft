# Aide Dolisoft

« Aide Dolisoft » est **RustDesk** (https://github.com/rustdesk/rustdesk, licence AGPL-3.0) renommé et préréglé pour l'aide à distance des clients de Dolisoft NG.

## Ce qui change par rapport à RustDesk

- `aide/appliquer.py` (appliqué avant la construction) :
  - nom « Aide Dolisoft » écrit dans le programme (son propre dossier de réglages et son propre canal : aucun conflit avec un RustDesk déjà installé) ;
  - la clé publique du « client personnalisé » est celle de Dolisoft (un custom.txt d'un autre éditeur est refusé) ;
  - icône de Dolisoft.
- `aide/reglages-imposes.json` (écrit dans le programme à la construction) impose les réglages :
  - mot de passe d'une fois seulement, en chiffres, 8 chiffres ;
  - entrée avec ce mot de passe, sans clic « Accepter » ;
  - pas de mise à jour automatique ;
  - réglages de sécurité, de réseau et de serveur cachés ;
  - pas de bandeau « Installer » (Aide Dolisoft ne s'installe pas comme service).
- `aide/serveur.json` (écrit dans le programme à la construction) : adresse du serveur d'aide de Dolisoft (serveur libre `rustdesk-server`), de son relais, et sa clé publique, à la place des serveurs publics de RustDesk.
- `.github/workflows/aide-dolisoft.yml` : construction Windows 64 bits (tirée de `flutter-build.yml`).

Tout le reste est le code de RustDesk, sans changement. La licence AGPL-3.0 s'applique à ce dépôt.
