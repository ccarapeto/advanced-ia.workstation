# Advanced IA Workstation

**Laboratorio personal de Administración de Sistemas e Inteligencia Artificial**

Proyecto orientado al diseño, despliegue y documentación de una workstation Linux para experimentar con Inteligencia Artificial local, administración de sistemas, automatización y computación acelerada por GPU.

> El objetivo no es únicamente instalar herramientas, sino construir un entorno reproducible, verificable y documentado siguiendo una metodología profesional de sistemas.

## Objetivos

- Diseñar una workstation Linux estable y mantenible.
- Integrar una GPU NVIDIA en un entorno de computación para IA.
- Gestionar entornos Python aislados y reproducibles.
- Validar funcionalmente PyTorch y CUDA.
- Documentar decisiones, incidencias y procedimientos de troubleshooting.
- Utilizar Git y GitHub como herramientas de trazabilidad y portfolio técnico.

## 📚 Documentación del proyecto

### 📘 Enterprise Edition

Documentación técnica completa del proyecto, incluyendo arquitectura, decisiones de ingeniería, troubleshooting, infraestructura, metodología y evidencias técnicas.

[📄 Consultar Enterprise Edition](docs/enterprise/Advanced_IA_Workstation_Enterprise_Edicion_Profesional.pdf)

---

### 🗺️ Roadmap Técnico 2026

Plan de evolución del proyecto, fases de implementación, hitos, criterios de aceptación, gestión de riesgos y planificación técnica.

[📄 Consultar Roadmap Técnico 2026](docs/roadmap/Advanced_IA_Workstation_Roadmap_2026_Enterprise.pdf)

> La Enterprise Edition documenta el estado actual del proyecto. El Roadmap define su evolución prevista y se actualiza conforme cada fase queda implementada y validada.
## Arquitectura

```text
Hardware
   ↓
UEFI
   ↓
Ubuntu Linux
   ↓
Controlador NVIDIA
   ↓
CUDA / soporte GPU
   ↓
Miniconda
   ↓
Python
   ↓
PyTorch
   ↓
Aplicaciones y experimentos de IA
```

## Plataforma

| Componente | Configuración |
|---|---|
| CPU | AMD Ryzen AI |
| RAM | 32 GB DDR5 |
| GPU | NVIDIA GeForce RTX 5070 Laptop GPU |
| Almacenamiento | SSD NVMe 1 TB |
| Sistema operativo | Ubuntu Linux |

> Las versiones exactas de Ubuntu, kernel, controlador NVIDIA, Python, PyTorch y CUDA se documentarán a partir de las salidas verificadas de la workstation.

## Tecnologías

**Sistemas:** Linux · Ubuntu · UEFI · Bash  
**Desarrollo:** Python · Miniconda · Git · GitHub  
**IA / GPU:** NVIDIA · CUDA · PyTorch  
**Herramientas:** Visual Studio Code · utilidades de diagnóstico Linux

## Metodología

El laboratorio se administra por capas. Cada modificación relevante se valida antes de continuar con la siguiente fase:

1. Verificación del sistema y hardware.
2. Validación del controlador NVIDIA.
3. Comprobación del soporte CUDA.
4. Creación de un entorno Python aislado.
5. Instalación y validación de PyTorch.
6. Ejecución de pruebas funcionales sobre GPU.
7. Documentación de incidencias, solución y resultado.

## Validación de GPU

Ejemplo de prueba diagnóstica:

```python
import torch

print("PyTorch:", torch.__version__)
print("CUDA disponible:", torch.cuda.is_available())

if torch.cuda.is_available():
    print("GPU:", torch.cuda.get_device_name(0))
    a = torch.randn((2048, 2048), device="cuda")
    b = torch.randn((2048, 2048), device="cuda")
    c = a @ b
    torch.cuda.synchronize()
    print("Operación completada:", c.shape)
```

La versión publicada del proyecto incorporará resultados reales obtenidos en la workstation.

## Troubleshooting

El diagnóstico sigue un enfoque estructurado:

**Observar → Acotar la capa → Recoger evidencia → Formular hipótesis → Cambiar una variable → Validar → Documentar**

Este método permite distinguir problemas de hardware, sistema operativo, controlador, CUDA, entorno Python o aplicación antes de modificar componentes innecesariamente.

## Competencias demostradas

- Administración de sistemas Linux.
- Diagnóstico y resolución estructurada de incidencias.
- Gestión de entornos Python.
- Integración de GPU NVIDIA.
- PyTorch y computación acelerada.
- Automatización y scripting.
- Git/GitHub y control de versiones.
- Documentación técnica y reproducibilidad.

## Roadmap

Próximas líneas de evolución, que **no se presentan como implementadas hasta disponer de una validación real**:

- LLM locales.
- Automatización avanzada con Python/Bash.
- Docker.
- RAG.
- Whisper y procesamiento de voz.
- Monitorización de CPU, RAM, almacenamiento y GPU.
- Pruebas automatizadas / CI.

## Estado

**Proyecto en evolución.** Las funcionalidades se incorporan progresivamente y se documentan únicamente después de ser verificadas.

## Autor

**Carlos Carapeto**  
Técnico de Sistemas · Administración de Sistemas · Desarrollo e Inteligencia Artificial

