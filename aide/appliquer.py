# « Aide Dolisoft » : RustDesk renommé et préréglé pour l'aide à distance de Dolisoft NG.
# Ce script modifie les sources de RustDesk avant la construction (appelé par .github/workflows/aide-dolisoft.yml).
# Changements (publiés ici, licence AGPL-3.0 de RustDesk) :
#  1. clé publique du « client personnalisé » remplacée par celle de Dolisoft : seul aide/custom.txt, signé par Dolisoft, est accepté ;
#  2. nom affiché « Aide Dolisoft » (fenêtres, propriétés du fichier) ;
#  3. icône de Dolisoft.
# Les réglages imposés (mot de passe d'une fois seulement, entrée par mot de passe, pas de mise à jour automatique…) sont
# dans aide/custom.txt (contenu lisible : aide/reglages.json), placé à côté de l'exécutable.
import pathlib, shutil, sys
R = pathlib.Path(__file__).resolve().parent.parent
def edit(rel, old, new, count=1):
    p = R / rel; s = p.read_text(encoding='utf-8')
    n = s.count(old)
    if n < count: sys.exit(f'{rel} : texte introuvable : {old!r}')
    p.write_text(s.replace(old, new), encoding='utf-8'); print('modifié', rel, n)
pub = (R / 'aide/cle-publique.txt').read_text().strip()
edit('src/common.rs', 'const KEY: &str = "5Qbwsde3unUcJBtrx9ZkvUmwFNoExHzpryHuPUdqlWM=";', f'const KEY: &str = "{pub}";')
edit('flutter/windows/runner/main.cpp', 'std::wstring app_name = L"RustDesk";', 'std::wstring app_name = L"Aide Dolisoft";')
edit('flutter/windows/runner/Runner.rc', 'VALUE "FileDescription", "RustDesk Remote Desktop"', 'VALUE "FileDescription", "Aide Dolisoft (RustDesk)"')
edit('flutter/windows/runner/Runner.rc', 'VALUE "ProductName", "RustDesk"', 'VALUE "ProductName", "Aide Dolisoft"')
for ico in ('res/icon.ico', 'res/tray-icon.ico', 'flutter/windows/runner/resources/app_icon.ico'):
    shutil.copyfile(R / 'aide/icon.ico', R / ico); print('icône', ico)
