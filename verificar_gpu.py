import torch

print("====================================================")
print("🚀 LABORATORIO ACTIVADO: DETECCIÓN DE HARDWARE")
print("====================================================")
gpu_disponible = torch.cuda.is_available()
print(f"¿Gráfica detectada por PyTorch?: {'SÍ (Perfecto)' if gpu_disponible else 'NO'}")

if gpu_disponible:
    print(f"Modelo de GPU en uso: {torch.cuda.get_device_name(0)}")
    print("\n🔥 Realizando multiplicación matricial en tu RTX 5070...")
    a = torch.rand(10000, 10000).cuda()
    b = torch.rand(10000, 10000).cuda()
    resultado = torch.matmul(a, b)
    print("✅ ¡Cálculo completado con éxito en milisegundos!")
print("====================================================")
