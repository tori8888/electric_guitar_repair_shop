eventos = []

recursos = {
    'estaciones': ['Estacion_Diagnostico', 'Banco_Trastes', 'Area_Electronica', 'Banco_Regulacion', 'Area_Limpieza'],
    'tecnicos': ['Tecnico_Senior', 'Tecnico_Junior', 'Aprendiz'],
    'herramientas': ['Kit_Soldadura', 'Multimetro_Digital', 'Pulidora_Electrica', 'Afinador_Strobotuner', 'Herramientas_Regulacion']
}


procesos_reparacion = [
    {'id': 'diagnostico', 'nombre': 'Diagnóstico General', 'duracion': 60},
    {'id': 'trastes', 'nombre': 'Ajuste de Trastes', 'duracion': 120},
    {'id': 'pastillas', 'nombre': 'Cambio de Pastillas', 'duracion': 90},
    {'id': 'clavijero', 'nombre': 'Regulación de Clavijero', 'duracion': 45},
    {'id': 'limpieza', 'nombre': 'Limpieza y Mantenimiento', 'duracion': 75}
]


corequisitos = [
    ['Kit_Soldadura', 'Tecnico_Senior'],
    ['Pulidora_Electrica', 'Tecnico_Senior'],
    ['cambio_pastillas', 'Kit_Soldadura']
]

exclusiones = [
    ['Area_Limpieza', 'Kit_Soldadura'],
    ['Pulidora_Electrica', 'Multimetro_Digital'],
    ['Aprendiz', 'Kit_Soldadura']
]


def planificar_evento():
    print("--- PLANIFICAR NUEVA REPARACIÓN ---")


    print("Procesos disponibles:")
    for i, proceso in enumerate(procesos_reparacion, 1):
        print(f"{i}. {proceso['nombre']} ({proceso['duracion']} min)")

    opcion = input("Selecciona el proceso (1-5): ")
    if opcion == '1':
        proceso = 'diagnostico'
        recursos_necesarios = ['Estacion_Diagnostico', 'Multimetro_Digital']
    elif opcion == '2':
        proceso = 'trastes'
        recursos_necesarios = ['Banco_Trastes', 'Pulidora_Electrica', 'Herramientas_Regulacion']
    elif opcion == '3':
        proceso = 'pastillas'
        recursos_necesarios = ['Area_Electronica', 'Kit_Soldadura', 'Multimetro_Digital']
    elif opcion == '4':
        proceso = 'clavijero'
        recursos_necesarios = ['Banco_Regulacion', 'Herramientas_Regulacion', 'Afinador_Strobotuner']
    elif opcion == '5':
        proceso = 'limpieza'
        recursos_necesarios = ['Area_Limpieza', 'Herramientas_Regulacion']
    else:
        print("Opción inválida")
        return

    print("\nTécnicos disponibles:")
    for i, tecnico in enumerate(recursos['tecnicos'], 1):
        print(f"{i}. {tecnico}")

    opcion_tecnico = input("Selecciona técnico (1-3): ")
    if opcion_tecnico == '1':
        tecnico = 'Tecnico_Senior'
    elif opcion_tecnico == '2':
        tecnico = 'Tecnico_Junior'
    elif opcion_tecnico == '3':
        tecnico = 'Aprendiz'
    else:
        print("Opción inválida")
        return

    recursos_seleccionados = recursos_necesarios + [tecnico]


    fecha = input("Fecha (AAAA-MM-DD): ")
    hora_inicio = input("Hora inicio (HH:MM): ")
    hora_fin = input("Hora fin (HH:MM): ")


    nuevo_evento = {
        'id': len(eventos) + 1,
        'proceso': proceso,
        'recursos': recursos_seleccionados,
        'fecha': fecha,
        'hora_inicio': hora_inicio,
        'hora_fin': hora_fin,
        'cliente': input("Nombre del cliente: ")
    }

    errores = []

    for coreq in corequisitos:
        recurso_principal = coreq[0]
        recurso_requerido = coreq[1]

        if recurso_principal in recursos_seleccionados:
            if recurso_requerido not in recursos_seleccionados:
                errores.append(f"ERROR: {recurso_principal} requiere {recurso_requerido}")

    for excl in exclusiones:
        recurso1 = excl[0]
        recurso2 = excl[1]

        if recurso1 in recursos_seleccionados and recurso2 in recursos_seleccionados:
            errores.append(f"ERROR: {recurso1} no puede usarse con {recurso2}")


    for evento_existente in eventos:
        if evento_existente['fecha'] == fecha:

            hora_inicio_existente = evento_existente['hora_inicio']
            hora_fin_existente = evento_existente['hora_fin']


            recursos_comunes = []
            for recurso in recursos_seleccionados:
                if recurso in evento_existente['recursos']:
                    recursos_comunes.append(recurso)

            if recursos_comunes:
                # Verificar conflicto de horario simple
                if not (hora_fin <= hora_inicio_existente or hora_inicio >= hora_fin_existente):
                    errores.append(f"Conflicto: Recursos {recursos_comunes} ocupados en evento '{evento_existente['proceso']}'")

    # Mostrar resultados de validación
    if errores:
        print("\n--- ERRORES DE VALIDACIÓN ---")
        for error in errores:
            print(error)
        print("Evento NO planificado")
    else:
        eventos.append(nuevo_evento)
        print("\n✅ Evento planificado exitosamente!")
        print(f"ID: {nuevo_evento['id']}")
        print(f"Proceso: {proceso}")
        print(f"Recursos: {recursos_seleccionados}")

def buscar_hueco():
    print("\n--- BUSCAR HUECO DISPONIBLE ---")

    # Seleccionar proceso
    print("Procesos disponibles:")
    for i, proceso in enumerate(procesos_reparacion, 1):
        print(f"{i}. {proceso['nombre']} ({proceso['duracion']} min)")

    opcion = input("Selecciona el proceso (1-5): ")
    if opcion == '1':
        proceso = 'diagnostico'
        recursos_necesarios = ['Estacion_Diagnostico', 'Multimetro_Digital']
        duracion = 60
    elif opcion == '2':
        proceso = 'trastes'
        recursos_necesarios = ['Banco_Trastes', 'Pulidora_Electrica', 'Herramientas_Regulacion']
        duracion = 120
    elif opcion == '3':
        proceso = 'pastillas'
        recursos_necesarios = ['Area_Electronica', 'Kit_Soldadura', 'Multimetro_Digital']
        duracion = 90
    elif opcion == '4':
        proceso = 'clavijero'
        recursos_necesarios = ['Banco_Regulacion', 'Herramientas_Regulacion', 'Afinador_Strobotuner']
        duracion = 45
    elif opcion == '5':
        proceso = 'limpieza'
        recursos_necesarios = ['Area_Limpieza', 'Herramientas_Regulacion']
        duracion = 75
    else:
        print("Opción inválida")
        return

    # Buscar en los próximos días
    fecha_busqueda = input("Buscar desde fecha (YYYY-MM-DD): ")

    print(f"\nBuscando hueco para {procesos_reparacion[int(opcion)-1]['nombre']}...")
    print(f"Recursos necesarios: {recursos_necesarios}")

    # Simulación simple de búsqueda
    huecos_encontrados = []

    for dia in range(7):  # Buscar en 7 días
        for hora in [9, 11, 14, 16]:  # Horarios posibles
            hora_inicio_propuesta = f"{hora:02d}:00"
            hora_fin_propuesta = f"{hora + duracion//60:02d}:{duracion%60:02d}"
            fecha_propuesta = fecha_busqueda  # Simplificado

            # Verificar si este hueco está disponible
            conflicto_encontrado = False

            for evento in eventos:
                if evento['fecha'] == fecha_propuesta:
                    # Verificar superposición
                    if not (hora_fin_propuesta <= evento['hora_inicio'] or hora_inicio_propuesta >= evento['hora_fin']):
                        # Verificar recursos en común
                        for recurso in recursos_necesarios:
                            if recurso in evento['recursos']:
                                conflicto_encontrado = True
                                break

            if not conflicto_encontrado:
                huecos_encontrados.append({
                    'fecha': fecha_propuesta,
                    'hora_inicio': hora_inicio_propuesta,
                    'hora_fin': hora_fin_propuesta
                })

    # Mostrar resultados
    if huecos_encontrados:
        print("\n🎯 HUECOS DISPONIBLES ENCONTRADOS:")
        for i, hueco in enumerate(huecos_encontrados, 1):
            print(f"{i}. Fecha: {hueco['fecha']} | Hora: {hueco['hora_inicio']} - {hueco['hora_fin']}")
    else:
        print("\n❌ No se encontraron huecos disponibles en los próximos días")

def listar_eventos():
    print("\n--- EVENTOS PROGRAMADOS ---")

    if not eventos:
        print("No hay eventos programados")
        return

    for evento in eventos:
        print(f"\n📅 ID: {evento['id']}")
        print(f"   Proceso: {evento['proceso']}")
        print(f"   Cliente: {evento['cliente']}")
        print(f"   Fecha: {evento['fecha']}")
        print(f"   Horario: {evento['hora_inicio']} - {evento['hora_fin']}")
        print(f"   Recursos: {evento['recursos']}")

def eliminar_evento():
    print("\n--- ELIMINAR EVENTO ---")

    if not eventos:
        print("No hay eventos para eliminar")
        return

    listar_eventos()

    try:
        id_eliminar = int(input("\nID del evento a eliminar: "))
    except:
        print("ID inválido")
        return

    # Buscar y eliminar evento
    for i in range(len(eventos)):
        if eventos[i]['id'] == id_eliminar:
            evento_eliminado = eventos.pop(i)
            print(f"✅ Evento {id_eliminar} eliminado: {evento_eliminado['proceso']}")
            return

    print("❌ Evento no encontrado")

# ========== MENÚ PRINCIPAL ==========

def mostrar_menu():
    print("\n" + "="*50)
    print("🎸 TALLER DE REPARACIÓN DE GUITARRAS")
    print("="*50)
    print("1. Planificar nueva reparación")
    print("2. Buscar hueco disponible")
    print("3. Listar eventos programados")
    print("4. Eliminar evento")
    print("5. Salir")
    print("="*50)

#  PROGRAMA PRINCIPAL

print("Bienvenido al Sistema de Gestión del Taller de Guitarras")

while True:
    mostrar_menu()
    opcion = input("Selecciona una opción (1-5): ")

    if opcion == '1':
        planificar_evento()
    elif opcion == '2':
        buscar_hueco()
    elif opcion == '3':
        listar_eventos()
    elif opcion == '4':
        eliminar_evento()
    elif opcion == '5':
        print("¡Hasta luego! 🎸")
        break
    else:
        print("Opción inválida. Intenta de nuevo.")

    input("\nPresiona Enter para continuar...")
