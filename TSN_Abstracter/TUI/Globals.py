""" ***Implemented in __TSNA `v7.0.0`__***  

Global Variables and imports for the TUI Framework.  
Contains also the `Window` variable along with `TUI.init()` / `TUI.exit()` and the `curses` module import.
"""

from .. import App, Config, Log, String, TSNDL; # pyright: ignore[reportUnusedImport]

import curses, curses.textpad, enum, re; # pyright: ignore[reportUnusedImport]

from dataclasses import dataclass; # pyright: ignore[reportUnusedImport]
from typing import Any, Callable, cast; # pyright: ignore[reportUnusedImport]





Window: curses.window = curses.initscr();










def init() -> None:
	""" ***Implemented in __TSNA `v7.0.0`__***  

	tbd
	"""
	Window.move(0,0);
	Window.erase();
	Window.refresh();
	Window.keypad(True);
	#Window.nodelay(True); # See TUI.Input.get();
	curses.noecho();
	curses.cbreak();
	curses.start_color();
	curses.use_default_colors();

	Config.System.TUI_Enabled = True;

	# A quick and dirty way to initialize every single SNC Color for curses
	if (curses.COLORS - 1) >= 70:
		COLORS: list[str] = ["Black", "Grey", "White", "Red", "Orange", "Yellow", "Green", "Cyan", "Blue", "Purple", "Pink"];
		SCHEMES: list[str] = ["Abyss", "Night", "Moon", "Sky", "Day", "Sun"];
		for si, scheme in enumerate(SCHEMES):
			for ci, color in enumerate(COLORS):
				Number: int = (si * 10) + ci;
				curses.init_color(Number, *[round(x*(1000/255)) for x in eval(f"TSNDL.Color.{scheme}.{color}")]);
				curses.init_pair(Number, Number, -1);



def revert() -> None:
	""" ***Implemented in __TSNA `v7.0.0`__***  

	tbd
	"""
	Window.move(0,0);
	Window.clear();
	Window.refresh();
	curses.echo();
	curses.nocbreak();
	Window.keypad(False);
	#Window.nodelay(False);
	curses.endwin();
	curses.reset_shell_mode();

	Config.System.TUI_Enabled = False;










revert(); # Creating the window object somewhat runs a partial Init which screws up everything, so we run an exit.