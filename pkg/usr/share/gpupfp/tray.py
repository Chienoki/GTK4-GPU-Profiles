#!/usr/bin/env python3
import subprocess
import gi

gi.require_version("Gtk", "3.0")
gi.require_version("AyatanaAppIndicator3", "0.1")
from gi.repository import Gtk, AyatanaAppIndicator3


def get_current_mode():
    try:
        out = subprocess.check_output(
            ["system76-power", "graphics"], text=True, stderr=subprocess.DEVNULL
        ).strip()
        return out
    except Exception:
        return "unknown"


def set_mode(_widget, mode):
    subprocess.Popen(["pkexec", "system76-power", "graphics", mode])


def open_main_window(_widget):
    subprocess.Popen(["gpupfp"])


def build_menu():
    menu = Gtk.Menu()

    current = Gtk.MenuItem(label=f"Current: {get_current_mode()}")
    current.set_sensitive(False)
    menu.append(current)
    menu.append(Gtk.SeparatorMenuItem())

    for mode in ("integrated", "hybrid", "nvidia", "compute"):
        item = Gtk.MenuItem(label=f"Switch to {mode.capitalize()}")
        item.connect("activate", set_mode, mode)
        menu.append(item)

    menu.append(Gtk.SeparatorMenuItem())

    open_item = Gtk.MenuItem(label="Open GPU Profiles")
    open_item.connect("activate", open_main_window)
    menu.append(open_item)

    quit_item = Gtk.MenuItem(label="Quit Tray")
    quit_item.connect("activate", Gtk.main_quit)
    menu.append(quit_item)

    menu.show_all()
    return menu


def main():
    indicator = AyatanaAppIndicator3.Indicator.new(
        "gpupfp-tray",
        "video-display",
        AyatanaAppIndicator3.IndicatorCategory.HARDWARE,
    )
    indicator.set_status(AyatanaAppIndicator3.IndicatorStatus.ACTIVE)
    indicator.set_menu(build_menu())
    Gtk.main()


if __name__ == "__main__":
    main()