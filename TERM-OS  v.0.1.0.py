from datetime import datetime
import json
import urllib.parse
import urllib.request
import socket
import questionary
import secrets
import os
import time
import randfacts
from rich.console import Console, Group
from rich.align import Align
from rich.panel import Panel
from rich.prompt import Prompt
from rich.rule import Rule
from rich.table import Table

# -------------------------------------------------
FECHAS_ESPECIALES = {
    (1, 1): ("🎉 ¡Feliz Año Nuevo! Que este año tu código compile a la primera.", "bold yellow"),
    (2, 14): ("💘 ¡Feliz Día de los Enamorados! Hoy el sistema funciona con amor.", "bold magenta"),
    (5, 25): ("🧻 ¡Feliz Día del Orgullo Friki! No olvides tu toalla.", "bold cyan"),
    (9, 13): ("💻 ¡Feliz Día del Programador! No te olvides de la tilde!!.", "bold green"),
    (9, 18): ("🇨🇱 ¡Felices Fiestas Patrias! Tiki-tiki-ti en la terminal.", "bold red"),
    (10, 31): ("🎃 ¡Feliz Halloween! Cuidado con los bugs fantasma en el código.", "bold orange1"),
    (12, 24): ("🎄 ¡Feliz Nochebuena! Preparando los paquetes navideños...", "bold green"),
    (12, 25): ("🎅 ¡Feliz Navidad! Te desea todo el equipo de TERM-OS.", "bold red"),
    (12, 31): ("🥂 ¡Feliz Víspera de Año Nuevo! Ultimo comando a ejecutar del año.", "bold yellow"),
}
hoy = datetime.now()
clave_hoy = (hoy.month, hoy.day)

def limpiar_pantalla():
  os.system("cls" if os.name == "nt" else "clear")


consola = Console()
def traducir_mymemory(texto, origen="en", destino="es"):
    texto_codificado = urllib.parse.quote(texto)
    url = f"https://api.mymemory.translated.net/get?q={texto_codificado}&langpair={origen}%7C{destino}"
    
    peticion = urllib.request.Request(
        url,
        headers={"User-Agent": "TERMOS/0.1.0"}
    )
    
    with urllib.request.urlopen(peticion, timeout=5) as respuesta:
        datos = json.loads(respuesta.read().decode("utf-8"))
        return datos["responseData"]["translatedText"]

def Game1():
  while True:
    intento = 0
    limpiar_pantalla()

    with consola.status("[bold cyan]Cargando juego..."):
      time.sleep(0.5)

    texto_game1 = Group (
      Align.center("¡Adivina el numero secreto!"),
      Align.center("Trata de hacerlo en la menor cantidad de intentos.")
    )
    exterior_game1 = Panel (
      texto_game1,
      border_style="bright_black",
      title="[bold cyan]Guess The Number!!![/bold cyan]",
      subtitle="[dim cyan]v.1.0[/dim cyan]"
    )
    consola.print(Align.center(exterior_game1))
    modo = questionary.select(
        "Seleciona limite de numero (Numero más bajo = menos dificultad)",
        choices=["20", "50", "100", "250"],
    ).ask()

    if modo is None:
      limpiar_pantalla()
      return

    modo = int(modo)
    numero = secrets.randbelow(modo) + 1

    while True:
      jugada = input("\n> ").strip().lower()

      if jugada == "exit":
        limpiar_pantalla()
        return

      if not jugada.isdigit():
        consola.print("[dim]Escribe un numero válido.[/dim]")
        continue
      jugada_num = int(jugada)
      if jugada_num < 1 or jugada_num > modo:
        consola.print(f"[dim]Escribe un numero del 1 al {modo}.")
        continue

      intento += 1

      if jugada_num < numero:
        consola.print("[dim]¡Sube más el numero![/dim]")
      elif jugada_num > numero:
        consola.print("[dim]¡Baja más el numero![/dim]")
      elif jugada_num == numero:
        consola.print(
            f"\n[bold yellow]¡ADIVINASTE! el numero es {numero}[/bold yellow]\n"
            f"[dim]Adivinaste en[/dim] [dim yellow]{intento} Intentos[/dim yellow]"
        )
        salida = questionary.select(
            "¿Jugar de nuevo?", choices=["Si", "No"]
        ).ask()

        if salida == "Si":
          break
        elif salida == "No" or salida is None:
          limpiar_pantalla()
          return
        
consola.print("[dim]Hecho con pasión por BatQuestions[/dim]")
with consola.status("[bold cyan]Iniciando TERM-OS...") as estado:
  time.sleep(1)
  estado.update("[bold cyan]Verificando conexion wifi...")
  time.sleep(1)
  def internet():
    try:
        socket.create_connection(("8.8.8.8", 53), timeout=3)
        return True
    except OSError:
        return False
  if internet() == True:
    estado.update("[bold cyan]Conectado...")
    time.sleep(0.40)
  else:
    estado.update("[bold cyan]Sin wifi...")
    time.sleep(1)
  limpiar_pantalla()

datos_respaldo = [
    "[bold yellow]¡100% libre de virus!",
    "[bold yellow]¡Hecho en Python en Linux Mint!",
    "[bold yellow]¡También prueba Terraria!",
    "[bold yellow]¿Sabias que los pulpos tienen 3 corazones?",
    "[bold yellow]¡Cargando píxeles imaginarios...",
    "[bold yellow]¡100% libre de errores (eso espero)!",
    "[bold yellow]¡Corriendo nativamente en Linux Mint!",
    "[bold yellow]¡También prueba Minecraft!",
    "[bold yellow]¡Ahora con más colores en la terminal!",
    "[bold yellow]¡Cuidado con los Creepers en el código!",
    "[bold yellow]¡Hecho con pura lógica y café!",
    "[bold yellow]¡No borres la carpeta raíz!",
    "[bold yellow]¡Incluye 100% más Python!",
    "[bold yellow]¡Modo hacker activado!",
    "[bold yellow]¡El pastel es una mentira!",
    "[bold yellow]¡No borres system32!.. ¡oh esto es linux!",
    "[bold yellow]Los pulpos tienen tres corazones y sangre azul.",
    (
        "[bold yellow]La miel nunca se echa a perder, incluso después de miles"
        " de años."
    ),
    "[bold yellow]Un día en Venus dura más que un año en Venus.",
    (
        "[bold yellow]Las nutrias marinas se toman de la mano al dormir para no"
        " separarse."
    ),
    "[bold yellow]El primer ratón de computadora estaba hecho de madera.",
    "[bold yellow]Los flamencos nacen de color gris, no rosa.",
    (
        "[bold yellow]Hay más estrellas en el universo que granos de arena en"
        " la Tierra."
    ),
    "[bold yellow]Los tiburones existen desde antes que los árboles.",
    (
        "[bold yellow]El corazón de una ballena azul es tan grande como un"
        " auto pequeño."
    ),
    (
        "[bold yellow]Los plátanos son técnicamente bayas, pero las fresas"
        " no."
    ),
    "[bold yellow]En Júpiter y Saturno llueven diamantes.",
    "[bold yellow]Las hormigas nunca duermen.",
    (
        "[bold yellow]El primer 'bug' informático real fue una polilla atrapada"
        " en una PC."
    ),
    (
        "[bold yellow]Los koalas tienen huellas dactilares casi idénticas a"
        " las humanas."
    ),
    (
        "[bold yellow]La Torre Eiffel puede crecer hasta 15 cm en verano por el"
        " calor."
    ),
]

if clave_hoy in FECHAS_ESPECIALES:
  mensaje_festivo, color_festivo = FECHAS_ESPECIALES[clave_hoy]
  panel_festivo = Panel(
      f"[{color_festivo}]{mensaje_festivo}[/{color_festivo}]",
      border_style=color_festivo,
      expand=False,
  )
  contenido_principal = Group(
      Align.center("Escribe [green]'help'[/green] para ver los comandos disponibles."),
      Align.center("Escribe [green]'exit'[/green] para salir del MiniOS."),
      Align.center(panel_festivo),
  )
else:
  contenido_principal = Group(
      Align.center("Escribe [green]'help'[/green] para ver los comandos disponibles."),
      Align.center("Escribe [green]'exit'[/green] para salir del MiniOS."),
  )

panel_exterior = Panel(
    contenido_principal,
    title="[bold cyan]TERM-OS[/bold cyan]",
    title_align="center",
    subtitle="[dim cyan]v.0.1.0[/dim cyan]",
    subtitle_align="center",
    border_style="bright_black",
    expand=False,
)

consola.print(Align.center(panel_exterior))

with consola.status("[bold cyan]Buscando dato curioso...[/bold cyan]", spinner="dots"):
  try:
    dato_en = randfacts.get_fact()
    dato_inicio = traducir_mymemory(dato_en)
    consola.print(f"[yellow]💡... {dato_inicio}[/yellow]")
  except Exception:
    consola.print(f"[yellow]💡... {secrets.choice(datos_respaldo)}[/yellow]")

primera_entrada = False
while True:
  if primera_entrada == False:
    consola.print(Rule(style="bright_black"))
  else:
    consola.print(Rule(" [cyan]TERM-OS[/cyan] [bright_black]|[/bright_black] [dim cyan]v.0.1.0[/dim cyan] ", style="bright_black"))
  mensaje = input("> ").strip().lower()
  primera_entrada = True
  if mensaje == "":
    limpiar_pantalla()
    continue

  if mensaje == "juego 1":
    Game1()

  elif mensaje == "exit":
    with consola.status("[bold red]APAGANDO..."):
      time.sleep(1)
    consola.print(Rule("[bold red]APAGADO[/bold red]", style="red"))
    break

  elif mensaje == "help":
    limpiar_pantalla()
    with consola.status("[bold cyan]Cargando lista..."):
      time.sleep(0.4)
    tabla = Table(
        title="Comandos disponibles", show_header=True, header_style="bold cyan"
    )
    tabla.add_column("Comando", style="dim", width=12)
    tabla.add_column("Descripción")
    tabla.add_row("help", "Muestra los comandos disponibles.")
    tabla.add_row("juego 1", "Juega a adivinar el número secreto.")
    tabla.add_row("exit", "Salir del MiniOS.")
    consola.print(tabla)

    Prompt.ask("Pulsa [green]'Enter'[/green] para volver")
    limpiar_pantalla()
    continue

  else:
    limpiar_pantalla()
    consola.print(
        Rule(
            "[bold red][[ERROR]][/bold red] [red]Comando desconocido[/red]",
            style="red",
        )
    )