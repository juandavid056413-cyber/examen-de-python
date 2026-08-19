import json
import os

def cargar_datos():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    ruta_json = os.path.join(base_dir, "datos.json")
    if not os.path.exists(ruta_json):
        ruta_json = "datos.json"
    
    if not os.path.exists(ruta_json):
        return {"campers": {}}
        
    try:
        with open(ruta_json, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {"campers": {}}

def guardar_datos(datos):
    base_dir = os.path.dirname(os.path.abspath(__file__))
    ruta_json = os.path.join(base_dir, "datos.json")
    if not os.path.exists(ruta_json) and not os.path.exists("datos.json"):
        ruta_json = "datos.json"
    else:
        ruta_json = os.path.join(base_dir, "datos.json")
        
    with open(ruta_json, "w", encoding="utf-8") as f:
        json.dump(datos, f, indent=4, ensure_ascii=False)

def exportar_historial():
    id_camper = input("\nIngrese ID del camper a exportar: ").strip()
    datos = cargar_datos()
    campers = datos.get("campers", {})

    if id_camper not in campers:
        print(f"\n[!] Error: No existe un camper con el ID '{id_camper}'.")
        return

    camper = campers[id_camper]
    datos_personales = camper.get("datos_personales", {})
    rutas_asignadas = camper.get("rutas_asignadas", [])
    modulos_cursados = camper.get("modulos_cursados", [])
    notas_por_modulo = camper.get("notas_por_modulo", {})
    evolucion_estado = camper.get("estado_academico", [])

    if notas_por_modulo:
        promedio_final = sum(notas_por_modulo.values()) / len(notas_por_modulo)
    else:
        promedio_final = 0.0

    historial = {
        "id_camper": id_camper,
        "datos_personales": datos_personales,
        "rutas_asignadas": rutas_asignadas,
        "modulos_cursados": modulos_cursados,
        "notas_por_modulo": notas_por_modulo,
        "evolucion_estado_academico": evolucion_estado,
        "promedio_final": round(promedio_final, 2)
    }

    os.makedirs("reports", exist_ok=True)
    nombre_archivo = f"reports/historial_{id_camper}.json"
    
    with open(nombre_archivo, "w", encoding="utf-8") as f:
        json.dump(historial, f, indent=4, ensure_ascii=False)

    print("\n" + "="*50)
    print(f"       RESUMEN DE HISTORIAL - ID: {id_camper}")
    print("="*50)
    print(f"• Módulos cursados: {', '.join(modulos_cursados) if modulos_cursados else 'Ninguno'}")
    print(f"• Promedio final:   {promedio_final:.2f}")
    print("="*50)
    print(f"[¡ÉXITO!] Archivo generado en: {nombre_archivo}\n")

def registrar_camper():
    print("\n" + "-"*40)
    print("      REGISTRO DE NUEVO CAMPER")
    print("-"*40)
    id_camper = input("Ingrese ID (Documento): ").strip()
    if not id_camper:
        print("[!] El ID no puede estar vacío.")
        return

    datos = cargar_datos()
    if "campers" not in datos:
        datos["campers"] = {}

    if id_camper in datos["campers"]:
        print("[!] Este ID ya se encuentra registrado.")
        return

    nombre = input("Nombre(s): ").strip()
    apellidos = input("Apellido(s): ").strip()
    telefono = input("Teléfono: ").strip()
    ruta = input("Ruta asignada (ej: Python Fullstack): ").strip()

    datos["campers"][id_camper] = {
        "datos_personales": {
            "nombre": nombre,
            "apellidos": apellidos,
            "telefono": telefono
        },
        "rutas_asignadas": [ruta] if ruta else [],
        "modulos_cursados": ["Fundamentos"],
        "notas_por_modulo": {"Fundamentos": 4.5},
        "estado_academico": [{"estado": "Inscrito", "fecha": "2026-06-01"}]
    }

    guardar_datos(datos)
    print(f"\n[¡ÉXITO!] Camper con ID {id_camper} registrado y guardado en datos.json.\n")

def menu_principal():
    while True:
        print("\n" + "="*50)
        print("   SISTEMA DE GESTION CAMPUSLANDS")
        print("="*50)
        print("1. Registrar nuevo camper")
        print("2. Exportar historial de camper")
        print("3. Salir")
        print("="*50)

        opcion = input("Seleccione una opcion: ").strip()

        if opcion == "1":
            registrar_camper()
        elif opcion == "2":
            exportar_historial()
        elif opcion == "3":
            print("\nSaliendo del sistema. ¡Mucho éxito!")
            break
        else:
            print("[!] Opción inválida. Intente nuevamente.")

if __name__ == "__main__":
    menu_principal()