---

title: "alacarte(1)"
name: "alacarte"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alacarte/"
description: "alacarte – Edit freedesktop.org menus"
---

<p>alacarte – Edit freedesktop.org menus</p> <h2>SYNOPSIS</h2>
<pre><code>alacarte</code></pre><h2>DESCRIPTION</h2>
<p>alacarte is a graphical editor for the freedesktop.org menus that are used by many desktop environments. It can also edit and create application desktop files.</p> <h2>OPTIONS</h2>
<p><b>alacarte</b> does not accept any commandline options.</p> <h2>ENVIRONMENT</h2>
<p><b>XDG_CONFIG_DIRS</b></p>
<p><b>alacarte</b> looks in the menus subdirectory of these directories for menu files. The default location for menu files is /etc/xdg/menus.</p>
<p><b>XDG_DATA_DIRS</b></p>
<p><b>alacarte</b> looks in the applications subdirectory of these directories for desktop files. The default location for desktop files is /usr/share/applications.</p>
<p><b>XDG_CONFIG_HOME</b></p>
<p>The menus subdirectory of this directory is where <b>alacarte</b> stores modified menu files. The default location for modified menu files is <b>$HOME</b>/.config/menus.</p>
<p><b>XDG_DATA_HOME</b></p>
<p>The applications subdirectory of this directory is where <b>alacarte</b> stores modified and newly created desktop files. The default location for these is <b>$HOME</b>/.local/share/applications.</p>
<p><b>XDG_MENU_PREFIX</b></p>
<p><b>alacarte</b> is editing the menus defined by the file <b>$XDG_MENU_PREFIX</b>applications.menu. GNOME uses the menu file gnome-applications.menu.</p>
