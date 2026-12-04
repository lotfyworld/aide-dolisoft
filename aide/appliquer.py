# « Aide Dolisoft » : RustDesk renommé et préréglé pour l'aide à distance de Dolisoft NG.
# Ce script modifie les sources de RustDesk avant la construction (appelé par .github/workflows/aide-dolisoft.yml).
# Changements (publiés ici, licence AGPL-3.0 de RustDesk) :
#  1. nom « Aide Dolisoft » écrit dans le programme (fenêtres, dossier de réglages, canal interne : jamais de conflit avec un RustDesk déjà installé) ;
#  2. réglages imposés écrits dans le programme (aide/reglages-imposes.json) : mot de passe d'une fois seulement, entrée par mot de passe,
#     pas de mise à jour automatique, réglages de sécurité cachés. (Essai du 02/12/2026 : un fichier custom.txt signé faisait s'arrêter
#     le programme au démarrage, code 3 ; on n'utilise donc pas de fichier à côté de l'exécutable.)
#  3. clé publique du « client personnalisé » remplacée par celle de Dolisoft : un custom.txt d'un autre éditeur est refusé ;
#  4. icône de Dolisoft ;
#  5. serveur d'aide de Dolisoft (aide/serveur.json) à la place des serveurs publics de RustDesk, et pas de bandeau « Installer ».
import pathlib, shutil, sys
R = pathlib.Path(__file__).resolve().parent.parent
def edit(rel, old, new, count=1):
    p = R / rel; s = p.read_text(encoding='utf-8')
    n = s.count(old)
    if n < count: sys.exit(f'{rel} : texte introuvable : {old!r}')
    p.write_text(s.replace(old, new), encoding='utf-8'); print('modifié', rel, n)
pub = (R / 'aide/cle-publique.txt').read_text().strip()
edit('src/common.rs', 'const KEY: &str = "5Qbwsde3unUcJBtrx9ZkvUmwFNoExHzpryHuPUdqlWM=";', f'const KEY: &str = "{pub}";')
edit('libs/hbb_common/src/config.rs', 'pub static ref APP_NAME: RwLock<String> = RwLock::new("RustDesk".to_owned());',
     'pub static ref APP_NAME: RwLock<String> = RwLock::new("Aide Dolisoft".to_owned());')
# Réglages imposés : appliqués au tout début de load_custom_client (appelé au démarrage par core_main et par l'écran Flutter).
reglages = (R / 'aide/reglages-imposes.json').read_text(encoding='utf-8')
json_lit = 'r#"' + reglages.replace(chr(10), ' ') + '"#'
# Serveur d'aide de Dolisoft (aide/serveur.json) : adresse du serveur, du relais et clé publique du serveur, écrites dans le programme
# (elles passent avant tout réglage du PC). « disable-installation » : pas de bandeau « Installer » (Aide Dolisoft ne s'installe pas
# comme service et ne démarre jamais seul).
import json
serveur = json.loads((R / 'aide/serveur.json').read_text(encoding='utf-8'))
assert set(serveur) == {'custom-rendezvous-server', 'relay-server', 'key'}, serveur
assert all(isinstance(x, str) and x and '"' not in x and chr(92) not in x for x in serveur.values()), serveur
serveur_rs = ''.join(f'    config::OVERWRITE_SETTINGS.write().unwrap().insert("{k}".to_owned(), "{x}".to_owned());' + chr(10)
                     for k, x in serveur.items())
serveur_rs += '    config::HARD_SETTINGS.write().unwrap().insert("disable-installation".to_owned(), "Y".to_owned());' + chr(10)
edit('src/common.rs', 'pub fn load_custom_client() {', '''fn aide_dolisoft_settings() {
    // Aide Dolisoft : réglages imposés (voir aide/reglages-imposes.json).
    let Ok(v) = serde_json::from_str::<serde_json::Value>(''' + json_lit + ''') else {
        log::error!("Aide Dolisoft: reglages illisibles");
        return;
    };
    let mut d = HashMap::new();
    for s in keys::KEYS_DISPLAY_SETTINGS { d.insert(s.replace("_", "-"), s); }
    let mut l = HashMap::new();
    for s in keys::KEYS_LOCAL_SETTINGS { l.insert(s.replace("_", "-"), s); }
    let mut m = HashMap::new();
    for s in keys::KEYS_SETTINGS { m.insert(s.replace("_", "-"), s); }
    let mut b = HashMap::new();
    for s in keys::KEYS_BUILDIN_SETTINGS { b.insert(s.replace("_", "-"), s); }
    read_custom_client_advanced_settings(v, &d, &l, &m, &b, true);
''' + serveur_rs + '''}

pub fn load_custom_client() {
    aide_dolisoft_settings();''')
edit('flutter/windows/runner/main.cpp', 'std::wstring app_name = L"RustDesk";', 'std::wstring app_name = L"Aide Dolisoft";')
edit('flutter/windows/runner/Runner.rc', 'VALUE "FileDescription", "RustDesk Remote Desktop"', 'VALUE "FileDescription", "Aide Dolisoft (RustDesk)"')
edit('flutter/windows/runner/Runner.rc', 'VALUE "ProductName", "RustDesk"', 'VALUE "ProductName", "Aide Dolisoft"')
for ico in ('res/icon.ico', 'res/tray-icon.ico', 'flutter/windows/runner/resources/app_icon.ico'):
    shutil.copyfile(R / 'aide/icon.ico', R / ico); print('icône', ico)
