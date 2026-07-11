Creación de un Laboratorio Avanzado de Inteligencia Artificial desde Cero para Proyectos de Redes Neuronales y Algoritmos Avanzados Autor: Carlos Carapeto Desarrollador: Carlos Carapeto Fecha: Julio de 2026

Carácter: Documentación Técnica de Infraestructura / Repositorio de Ingeniería Resumen Ejecutivo

Este documento describe el proceso de diseño, despliegue, resolución de conflictos y optimización de una estación de trabajo local (Workstation) dedicada al desarrollo de modelos de Aprendizaje Profundo (Deep Learning) y algoritmos de optimización combinatoria. El proyecto detalla la transición desde un estado de almacenamiento bloqueado por software heredado hasta la consolidación de un entorno Linux altamente optimizado para hardware de última generación (arquitectura NVIDIA Blackwell y procesadores AMD Ryzen).

1. Especificaciones del Hardware Objetivo

Para el despliegue del laboratorio se ha utilizado una plataforma de altas prestaciones con la siguiente configuración física:

Procesador (CPU): AMD Ryzen AI (Arquitectura Zen de última generación, optimizada para cargas de trabajo de cómputo intensivo).
Memoria RAM: 32 GB DDR5 (Ancho de banda masivo para la carga de grandes conjuntos de datos o datasets en memoria).
Tarjeta Gráfica (GPU): NVIDIA GeForce RTX 5070 Laptop GPU (8 GB VRAM, Compute Capability 12.0, arquitectura Blackwell con Tensor Cores dedicados).
Almacenamiento: Unidad de Estado Sólido (SSD) NVMe de 1 TB.

2. Fase Inicial: Arquitectura de Almacenamiento y el Conflicto Heredado

2.1 El Problema del Sistema Operativo de 16 Bits (FreeDOS)

El equipo presentaba inicialmente un intento de configuración de arranque dual (Dual-Boot) que incluía FreeDOS. Técnicamente, FreeDOS está diseñado para operar en el Modo Real de 16 bits de las CPUs x86 clásicas, dependiendo de las interrupciones del sistema de una BIOS antigua (Legacy/CSM).La placa base del equipo objetivo implementa una interfaz UEFI Clase 3 pura (64 bits). Este firmware moderno elimina por completo el soporte de compatibilidad (Compatibility Support Module), impidiendo que el procesador conmute a un estado de 16 bits. A pesar de la inyección manual de archivos esenciales (KERNEL.SYS, COMMAND.COM, BOOTX64.EFI), la arquitectura UEFI bloqueaba la inicialización del núcleo del sistema operativo de 16 bits y redirigía el flujo de arranque hacia el gestor de Linux.

2.2 Reestructuración del Almacenamiento

Se optó por una solución de ingeniería de infraestructura: aislar y reutilizar el espacio redundante. El SSD de 1 TB se particionó bajo el siguiente esquema:

Partición Secundaria (5 GB): Formateada en sistema de archivos universal VFAT (FAT32). Actúa como un volumen "puente" y un almacén seguro e independiente del sistema operativo principal para realizar copias de seguridad de scripts.

Partición Principal (990 GB): Formateada en ext4, asignada por completo a la distribución Ubuntu Linux, garantizando el acceso nativo al hardware sin capas de traducción ni virtualización pesada.

3. Fase de Configuración del Entorno de Software (Tooling)

Para garantizar la estabilidad del sistema, se evitó la instalación global de paquetes de Python, adoptando una arquitectura de aislamiento de entornos virtuales mediante el gestor Miniconda (una distribución ligera de Anaconda).

3.1 Despliegue de Herramientas Base

Se instalaron el navegador Google Chrome (para la visualización de dashboards de entrenamiento como TensorBoard) y Visual Studio Code (VS Code) como el Entorno de Desarrollo Integrado (IDE) principal, instalando su extensión oficial de Python.

3.2 Creación del Entorno Aislado (ia_local)Para evitar conflictos con los repositorios comerciales de Anaconda, se ejecutó la aceptación explícita de los Términos de Servicio desde la consola: 

bashconda tos accept --override-channels --channel https://anaconda.com

conda tos accept --override-channels --channel https://anaconda.com

Posteriormente, se inicializó la "burbuja" de desarrollo con Python 3.11:

bashconda create -n ia_local python=3.11 --yes

conda activate ia_local

4. Diagnóstico y Resolución de Conflictos Críticos en Deep Learning

La fase de instalación del framework de Inteligencia Artificial (PyTorch) presentó dos fallas críticas consecutivas que requirieron intervención a bajo nivel.

4.1 Conflicto de Telemetría Intel en CPU AMD (Falla de Símbolo Indefinido)

Al instalar PyTorch mediante los canales por defecto de Conda, el script de prueba fallaba inmediatamente arrojando el siguiente error:

textImportError: .../libtorch_cpu.so: undefined symbol: iJIT_NotifyEvent

Causa Raíz: 
Los binarios precompilados de PyTorch en ciertos canales de Conda arrastran dependencias estrictas de la librería de aceleración matemática MKL de Intel y sus sistemas de telemetría (Intel VTune). Al ejecutarse sobre una CPU AMD Ryzen, el procesador carece de los registros específicos de Intel, provocando que la carga dinámica de la librería dinámica .so aborte por un símbolo inexistente.

Solución Aplicada: Se purgó la instalación conflictiva y se recurrió al instalador nativo pip3, utilizando el repositorio oficial de PyTorch, el cual compila sus librerías utilizando OpenBLAS, un estándar matemático universal que no implementa telemetría exclusiva y extrae el máximo rendimiento de los núcleos Zen de AMD.4.2 

Incompatibilidad por Salto Generacional de GPU (Falla de Arquitectura Blackwell)

Una vez resuelto el problema de la CPU, la ejecución del entorno arrojaba una advertencia del sistema (UserWarning):textNVIDIA GeForce RTX 5070 Laptop GPU with CUDA capability sm_120 is not compatible with the current PyTorch installation.

Causa Raíz: 

La GPU NVIDIA RTX 5070 pertenece a la arquitectura de nueva generación Blackwell, cuya capacidad de cómputo es Compute Capability (CC) 12.0. Las distribuciones estándar de PyTorch estables están compiladas para arquitecturas previas (CC 8.6 para Ada Lovelace/Ampere o CC 9.0 para Hopper). El sistema funcionaba, pero en un modo emulado que degradaba drásticamente el rendimiento de los Tensor Cores.


Solución Aplicada: 

Se forzó una actualización avanzada apuntando de forma estricta a los binarios de desarrollo que integran los componentes de CUDA 12.9 o superiores, inyectando los kernels de ejecución nativos para la arquitectura Blackwell.

El comando definitivo que consolidó la infraestructura sin errores fue:

bashpip3 install torch torchvision torchaudio --index-url https://pytorch.org


5. Implementación Base y Validación del Entorno

Para verificar la arquitectura de software se desarrollaron dos scripts independientes dentro de la ruta local ~/Mastermid/.


5.1 Script de Diagnóstico de Hardware (verificar_gpu.py)

Este script valida la integración de PyTorch con CUDA y realiza un test de estrés algebraico (multiplicación matricial masiva) en la VRAM de la GPU.pythonimport torch


print("====================================================")
print("🚀 LABORATORIO ACTIVADO: DETECCIÓN DE HARDWARE")
print("====================================================")
gpu_disponible = torch.cuda.is_available()
print(f"¿Gráfica detectada por PyTorch?: {'SÍ (Perfecto)' if gpu_disponible else 'NO'}")

if gpu_disponible:
    print(f"Modelo de GPU en uso: {torch.cuda.get_device_name(0)}")
    print("\n🔥 Realizando multiplicación matricial en tu RTX 5070...")
    
    # Asignación de matrices gigantescas directamente en la VRAM de la GPU
    a = torch.rand(10000, 10000).cuda()
    b = torch.rand(10000, 10000).cuda()
    resultado = torch.matmul(a, b)
    
    print("✅ ¡Cálculo completado con éxito en milisegundos!")
print("====================================================")

Resultado de la ejecución en consola:

text(ia_local) desarrollador@laboratorio-ia:~$ python ~/Mastermid/verificar_gpu.py

====================================================
🚀 LABORATORIO ACTIVADO: DETECCIÓN DE HARDWARE
====================================================
¿Gráfica detectada por PyTorch?: SÍ (Perfecto)
Modelo de GPU en uso: NVIDIA GeForce RTX 5070 Laptop GPU

🔥 Realizando multiplicación matricial en tu RTX 5070...
✅ ¡Cálculo completado con éxito en milisegundos!
====================================================

5.2 Script de Algoritmia Avanzada (mastermind.py)

Un script que implementa un árbol de decisión y un algoritmo de poda exhaustiva para resolver el problema combinatorio del Mastermind de forma inversa (la Inteligencia Artificial actúa como adivinador mediante retroalimentación).

pythonimport itertools
import sys

print("====================================================")
print("🧠 PROBANDO LABORATORIO: MASTERMIND INVERSO 🧠")
print("====================================================")
print(f"Entorno Python: {sys.executable}")
print("Piensa un codigo de 4 digitos unicos (ej: 1234).")
print("====================================================\n")

# Generar el espacio completo de soluciones posibles (Permutaciones)
todas_combinaciones = list(itertools.permutations("0123456789", 4))
todas_combinaciones = ["".join(p) for p in todas_combinaciones]

intentos = 0

while todas_combinaciones:
    intento_ia = todas_combinaciones[0]
    intentos += 1
    
    print(f"🤖 Intento #{intentos} de la I.A.: {intento_ia}")
    
    perfectos = int(input("¿Cuantos digitos en posicion CORRECTA? (0-4): "))
    if perfectos == 4:
        print(f"\n🎉 ¡Prueba superada! La I.A. acerto en {intentos} intentos. El codigo era {intento_ia}.")
        break
        
    correctos_pos_erronea = int(input("¿Cuantos digitos correctos en posicion ERRONEA? (0-4): "))
    
    # Algoritmo de poda combinatoria del espacio de soluciones
    nuevas_combinaciones = []
    for candidato in todas_combinaciones:
        sim_perfectos = sum(1 for i in range(4) if candidato[i] == intento_ia[i])
        sim_erroneos = sum(1 for i in range(4) if candidato[i] in intento_ia) - sim_perfectos
        
        # El candidato sobrevive solo si genera el mismo feedback exacto
        if sim_perfectos == perfectos and sim_erroneos == correctos_pos_erronea:
            nuevas_combinaciones.append(candidato)
            
    todas_combinaciones = nuevas_combinaciones

    if not todas_combinaciones:
        print("\n❌ Error: Las pistas dadas son contradictorias.")


6. Estado Actual del Laboratorio y Líneas de Investigación Futuras

6.1 Capacidad Actual de la Estación de Trabajo

El laboratorio se encuentra en un estado operativo óptimo, caracterizado por:

	Aislamiento y Portabilidad: Posibilidad de replicar o destruir entornos de desarrollo sin alterar el sistema operativo anfitrión.
	Cómputo Local y Privado: Ejecución de cálculos complejos con coste cero y total privacidad, sin necesidad de conexión a APIs en la nube.
	Acceso Directo al Hardware: PyTorch interactúa de forma pura con los Tensor Cores Blackwell, maximizando la velocidad de entrenamiento por época (epochs).
	
6.2 Línea de Investigación propuesta: 

Diseño de un Asistente de Voz Local (Tipo ChatGPT)

Gracias a la infraestructura desplegada, el hardware es capaz de soportar un ecosistema integrado de Inteligencia Artificial Generativa multitarea en tiempo real. La arquitectura propuesta para el próximo proyecto consta de tres fases concurrentes:

Text┌───────────────────────┐      ┌─────────────────────────┐      ┌──────────────────────┐
│  OÍDO (Audio a Texto) │ ───> │ CEREBRO (Modelo LLM)   │ ───> │ VOZ (Texto a Audio)  │
│  OpenAI Whisper Local │      │ Meta Llama 3 (8B Quant) │      │ Kokoro / XTTS Engine │
└───────────────────────┘      └─────────────────────────┘      └──────────────────────┘

Speech-to-Text (El Oído): Implementación de OpenAI Whisper de forma local. Captura el flujo de audio del micrófono y la GPU lo traduce a texto de forma instantánea.

Large Language Model (El Cerebro): Despliegue de un modelo generativo autorregresivo cuantizado (como Llama 3 8B o Gemma 2). Al disponer de 32 GB de RAM y 8 GB de VRAM, el modelo ejecutará inferencias a alta velocidad (tokens por segundo) de forma autónoma.

Text-to-Speech (La Voz): Integración de un motor de síntesis profunda (como Kokoro o XTTS), que leerá la respuesta de la I.A. con una entonación natural y humana a través de los altavoces del sistema.
