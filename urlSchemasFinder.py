import zipfile
import plistlib
import sys
import os

def extract_url_schemes(ipa_path):
    """
    Estrae gli URL schemes da un file IPA senza decomprimerlo completamente
    """
    try:
        with zipfile.ZipFile(ipa_path, 'r') as zf:
            # Cerca Info.plist all'interno dell'IPA
            plist_path = None
            for name in zf.namelist():
                if name.endswith('.app/Info.plist') and not name.startswith('__MACOSX'):
                    plist_path = name
                    break
            
            if not plist_path:
                print("Info.plist non trovato nell'IPA")
                return
            
            print(f" ദ്ദി(˵ •̀ ᴗ - ˵ ) ✧ Trovato Info.plist in: {plist_path}\n")
            
            # Legge e parsa il plist
            with zf.open(plist_path) as plist_file:
                plist_data = plist_file.read()
                plist = plistlib.loads(plist_data)
                bundle_id = plist.get('CFBundleIdentifier', 'N/D')
                display_name = plist.get('CFBundleDisplayName', plist.get('CFBundleName', 'N/D'))
                
                print(f"App: {display_name}")
                print(f"Bundle ID: {bundle_id}\n")
                
                # Cerca CFBundleURLTypes
                url_types = plist.get('CFBundleURLTypes', [])
                
                if not url_types:
                    print("Nessun URL scheme trovato in questa app")
                    return
                
                print(f"🔗 URL Schemes trovati ({len(url_types)} tipo/i):\n")
                
                for i, url_type in enumerate(url_types, 1):
                    url_name = url_type.get('CFBundleURLName', 'Default')
                    schemes = url_type.get('CFBundleURLSchemes', [])
                    
                    print(f"  [{i}] Nome: {url_name}")
                    if schemes:
                        for scheme in schemes:
                            print(f"      → {scheme}://")
                    else:
                        print("      → Nessuno schema in questa definizione")
                    print()
                    
    except zipfile.BadZipFile:
        print("Il file selezionato non è un IPA valido (ZIP corrotto)")
    except Exception as e:
        print(f"Errore durante l'elaborazione: {e}")

def main():
    # Se passato come argomento da riga di comando
    if len(sys.argv) > 1:
        ipa_path = sys.argv[1]
        if os.path.exists(ipa_path):
            extract_url_schemes(ipa_path)
        else:
            print(f"File non trovato: {ipa_path}")
    else:
        # Prova ad aprire finestra di selezione file (cross-platform)
        try:
            # Per macOS/Linux
            from tkinter import Tk
            from tkinter.filedialog import askopenfilename
            
            root = Tk()
            root.withdraw()  # Nascondi finestra principale
            root.attributes('-topmost', True) 
            
            ipa_path = askopenfilename(
                title="Seleziona file IPA",
                filetypes=[("IPA files", "*.ipa"), ("All files", "*.*")]
            )
            
            if ipa_path:
                extract_url_schemes(ipa_path)
            else:
                print("Nessun file selezionato ✌︎㋡")
                
        except ImportError:
            print("Uso: python script.py /path/to/app.ipa")
            print("Oppure installa tkinter per usare la selezione grafica (ᵕ—ᴗ—)")

if __name__ == "__main__":
    main()