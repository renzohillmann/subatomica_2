"""Ejecuta el cuaderno con el intérprete activo. Escribe solo al terminar sin errores."""
from pathlib import Path
import asyncio
import os
import sys

import nbformat
from nbclient import NotebookClient


def main():
    ruta = Path(__file__).resolve().with_name("subatomica_montecarlo.ipynb")
    notebook = nbformat.read(ruta, as_version=4)
    nbformat.validate(notebook)
    os.environ["PATH"] = str(Path(sys.executable).parent) + os.pathsep + os.environ["PATH"]

    def informar(cell, cell_index, **kwargs):
        if cell.cell_type == "code":
            print(f"Ejecutando celda {cell_index+1} de {len(notebook.cells)}", flush=True)

    cliente = NotebookClient(notebook, kernel_name="python3", timeout=300,
                             record_timing=False, on_cell_start=informar)
    # El cliente ZeroMQ de Jupyter usa lectores de sockets. En Windows elegimos
    # un bucle con add_reader para evitar un hilo auxiliar al cerrar el kernel.
    if sys.platform == "win32" and sys.version_info >= (3, 12):
        asyncio.run(cliente.async_execute(cwd=str(ruta.parent)),
                    loop_factory=asyncio.SelectorEventLoop)
    else:
        cliente.execute(cwd=str(ruta.parent))
    nbformat.validate(notebook)
    nbformat.write(notebook, ruta)
    print("Cuaderno ejecutado y validado.")


if __name__ == "__main__":
    main()

