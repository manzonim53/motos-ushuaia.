import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

# --- CONFIGURACIÓN PARA EL USUARIO ---
USUARIO = "TU_DNI"  # Cada compañero pone sus datos aquí
CONTRASEÑA = "TU_CLAVE"

# Definimos la ruta universal del Escritorio
escritorio = os.path.join(os.environ['USERPROFILE'], 'Desktop')
ruta_raiz = os.path.join(escritorio, "Procesamiento de Datos e IA")

def crear_carpetas_materia(nombre_materia):
    """Crea el árbol de carpetas para cada materia detectada."""
    subcarpetas = ["Clases(grabadas)", "Clases(Libro)", "Evaluaciones Semanales"]
    for sub in subcarpetas:
        path = os.path.join(ruta_raiz, nombre_materia, sub)
        os.makedirs(path, exist_ok=True)

def ejecutar_asistente_total():
    opts = Options()
    opts.add_experimental_option("detach", True) # Mantiene el navegador abierto
    driver = webdriver.Chrome(options=opts)
    
    # 1. ACCESO AUTOMÁTICO
    print("🔐 Iniciando sesión en el campus...")
    driver.get("https://politecnico.tdf.edu.ar/moodle/login/index.php")
    try:
        driver.find_element(By.ID, "username").send_keys(USUARIO)
        driver.find_element(By.ID, "password").send_keys(CONTRASEÑA)
        driver.find_element(By.ID, "loginbtn").click()
        time.sleep(4)
    except Exception as e:
        print(f"❌ Error de acceso: {e}")
        return

    # 2. ESCANEO DINÁMICO DE MATERIAS
    print("🔍 Identificando tus materias actuales...")
    elementos_cursos = driver.find_elements(By.CSS_SELECTOR, "h4.coursename a, .course-title a, .coursename a")
    mapa_materias = {c.text: c.get_attribute("href") for c in elementos_cursos if c.text}
    
    alertas_globales = []

    for nombre, link in mapa_materias.items():
        # Limpieza de nombre para carpetas de Windows
        n_limpio = "".join([c for c in nombre if c.isalnum() or c in (' ', '-', '_')]).strip()
        print(f"\n📂 Entrando a: {n_limpio}")
        crear_carpetas_materia(n_limpio)
        
        driver.get(link)
        time.sleep(2)

        # 3. COSECHA DE INFORMACIÓN Y ALERTAS
        links_encontrados = driver.find_elements(By.TAG_NAME, "a")
        grabaciones = []
        
        for e in links_encontrados:
            url = e.get_attribute("href")
            texto = e.text
            if not url: continue

            # Detectar Tareas, Foros y Cuestionarios (Alertas)
            if any(k in url for k in ["mod/assign", "mod/forum", "mod/quiz"]):
                tipo = "ENTREGA" if "assign" in url else "FORO" if "forum" in url else "EXAMEN"
                alertas_globales.append(f"[{tipo}] en {n_limpio}: {texto} -> {url}")

            # Detectar Grabaciones de Clases
            if any(k in texto.lower() for k in ["clase", "grabacion", "zoom", "encuentro", "sincronico"]):
                grabaciones.append(f"{texto}: {url}")

        # Guardar links de grabaciones en su carpeta correspondiente
        if grabaciones:
            path_g = os.path.join(ruta_raiz, n_limpio, "Clases(grabadas)", "links_clases.txt")
            with open(path_g, "w", encoding="utf-8") as f:
                f.write("\n".join(grabaciones))
            print(f"   ✔ {len(grabaciones)} links de clases organizados.")

    # 4. GENERACIÓN DEL REPORTE DE ALERTAS (En la carpeta raíz)
    if alertas_globales:
        path_a = os.path.join(ruta_raiz, "¡ALERTAS_PENDIENTES!.txt")
        with open(path_a, "w", encoding="utf-8") as f:
            f.write(f"📅 RESUMEN DE ACTIVIDADES - {time.strftime('%d/%m/%Y')}\n")
            f.write("="*50 + "\n")
            f.write("\n".join(alertas_globales))
        print(f"\n🔔 Reporte de alertas creado. ¡No te olvides de los foros!")

    print("\n✅ Proceso completado. Todo está en sus carpetas.")

if __name__ == "__main__":
    ejecutar_asistente_total()
    def ejecutar_asistente():
    opts = Options()
    opts.add_experimental_option("detach", True)
    driver = webdriver.Chrome(options=opts)
    
    # Intentamos entrar al campus
    url_campus = "https://politecnico.tdf.edu.ar/moodle/login/index.php"
    print(f"🌐 Intentando conectar a: {url_campus}")
    
    try:
        driver.get(url_campus)
        time.sleep(5) # Le damos tiempo extra por si internet está lento
        
        # Verificación: Si la página sigue en blanco o dio error de red
        if "politecnico" not in driver.current_url:
            print("❌ El navegador no pudo cargar la página automáticamente.")
            input("👉 Por favor, cargá la página del campus a mano en Chrome y luego presioná ENTER aquí...")
            
    except Exception as e:
        print(f"⚠️ Hubo un problema de red: {e}")
        input("👉 Cargá el campus manualmente en la ventana que se abrió y presioná ENTER...")

    # Una vez que la página cargó (ya sea solo o porque lo ayudaste)
    print("🔐 Procediendo al login...")
    # ... (el resto del código de login sigue igual)