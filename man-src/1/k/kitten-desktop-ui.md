---
title: "kitten-desktop-ui(1)"
name: "kitten-desktop-ui"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kitten-desktop-ui/"
description: "kitten-desktop-ui – kitten Documentation"
---

<p>kitten-desktop-ui - kitten Documentation</p> <h2>Overview</h2>
<p>Added in version 0.43.0.</p>

<p>Power users of terminals on Linux also often like to use bare bones window managers instead of full fledged desktop environments. This kitten helps provide parts of the desktop environment that are missing from such setups, and does so using keyboard friendly, terminal first, UI components. Some of its features are:</p> <ul> <li>Replace the typical File Open/Save dialogs used in GUI programs with the fast and keyboard centric choose-files kitten running in a semi-transparent kitty overlay.</li> <li>Allow simple command line based management of the desktop light/dark modes.</li>
</ul><h2>How to install</h2>
<p><b>Note:</b></p> <p>This kitten relies on the panel kitten under the hood to supply UI components. Check the documentation of that kitten to see if your window manager works with it.</p><p>First, run:</p> 
<pre>kitten desktop-ui enable-portal
</pre>
<p>Then, set the following two environment variables, <i>system wide</i>, that means in <b>/etc/environment</b> or the equivalent for your distribution:</p> 
<pre>QT_QPA_PLATFORMTHEME=xdgdesktopportal
GTK_USE_PORTAL=1
</pre>
<p>Finally, reboot. Now, when you open a file dialog in most GUI applications, it should open the choose-files kitten instead of a normal file open dialog. You can change the current light/dark mode of your desktop by running:</p> 
<pre>kitten desktop-ui set-color-scheme dark
kitten desktop-ui set-color-scheme light
</pre>
<p>Check the current value using:</p> 
<pre>dbus-send --session --print-reply --dest=org.freedesktop.portal.Desktop /org/freedesktop/portal/desktop org.freedesktop.portal.Settings.Read string:org.freedesktop.appearance string:color-scheme
</pre>
<h2>How it works</h2>
<p>Modern Linux desktops have so called portals &lt;https://flatpak.github.io/xdg-desktop-portal/docs/index.html&gt; that were invented for sandboxed applications and provide various facilities to such applications over DBUS, including file open dialogs, common desktop settings, etc. This kitten works by implementing a backend for some of these services.</p>
<p>Normal GUI applications can then be told to make use of these services, thereby allowing us to replace parts of the desktop experience as needed.</p>
<p>There are multiple competing implementations of the backends. Each desktop environment like KDE or GNOME has it's own backend and many window managers provide implementations for some backends as well. Service discovery and configuring which backend to use happens via the <b>xdg-desktop-portal</b> program, usually found at <b>/usr/lib/xdg-desktop-portal</b>.</p>
<p>It can be configured by files in <b>~/.local/share/xdg-desktop-portal</b>. See man portals.conf &lt;https://man.archlinux.org/man/portals.conf.5&gt;. The <b>kitten desktop-ui enable-portal</b> command takes care of the setup for you automatically. If you want to customize exactly which services to use this kitten for, run the command and then edit the conf file that the command says it has patched.</p> <h2>Troubleshooting</h2>
<p>First, ensure that DBUS is able to auto-start the kitten when it is needed. If the kitten is not already running, try the following command:</p> 
<pre>dbus-send --session --print-reply --dest=org.freedesktop.impl.portal.desktop.kitty \
    /net/kovidgoyal/kitty/portal org.freedesktop.DBus.Properties.GetAll \
    string:net.kovidgoyal.kitty.settings
</pre>
<p>If DBUS is able to start the kitten or if it is already running it will print out the version property, otherwise it will fail with an error. If it fails, check the file <b>~/.local/share/dbus-1/services/org.freedesktop.impl.portal.desktop.kitty.service</b> that should have been created by the <b>enable-portal</b> command. It's <b>Exec</b> key must point to the full path to the kitten executable.</p>
<p>Next, check that the XDG portal system is actually using this kitten for its settings backend. Run:</p> 
<pre>dbus-send --session --print-reply --dest=org.freedesktop.portal.Desktop \
    /org/freedesktop/portal/desktop org.freedesktop.portal.Settings.Read \
    string:net.kovidgoyal.kitty string:status
</pre>
<p>If this returns a reply then the kitten is being used, as expected. If it returns a not found error, then some other backend is being used for settings.</p>
<p>Read the <b>portals.conf</b> man page and run:</p> 
<pre>/usr/lib/xdg-desktop-portal -r v
</pre>
<p>this will output a lot of debug information, which should tell you which backend is chosen for which service. Read the debug output carefully to determine why the kitten is not being selected.</p>
<p>If some GUI applications are not using the choose-files kitten for their file select dialogs, then make sure the environment variables mentioned above are set, you can also try running the GUI application with them set explicitly, as:</p> 
<pre>QT_QPA_PLATFORMTHEME=xdgdesktopportal GTK_USE_PORTAL=1 my-gui-app
</pre>
<p>Note that not all applications use portals, so if some particular application is failing to use the portal but others work, report the issue to that applications' developers.</p> <h2>Configuration</h2>
<p>You can configure various aspects of the kitten's operation by creating a <b>desktop-ui-portal.conf</b> in your kitty config folder. See below for the supported configuration directives.</p> <h2>Appearance</h2> <dl> 
<dt><b>color_scheme</b></dt> 

</dl>
<pre>color_scheme no-preference
</pre>
<p>The color scheme for your system. This sets the initial value of the color scheme. It can be changed subsequently by using <b>kitten desktop-ui color-scheme</b>.</p> <dl> 
<dt><b>accent_color</b></dt> 

</dl>
<pre>accent_color cyan
</pre>
<p>The RGB accent color for your system, can be specified as a color name or in hex a decimal format.</p> <dl> 
<dt><b>contrast</b></dt> 

</dl>
<pre>contrast normal
</pre>
<p>The preferred contrast level.</p> <dl> 
<dt><b>file_chooser_size</b></dt> 

</dl><p>The size in lines and columns of the file chooser popup window. By default it is full screen. For example: <b>file_chooser_size 25 80</b> will cause the popup to be of size 25 lines and 80 columns. Note that if you use this option, depending on the compositor you are running, the popup window may not be properly modal.</p> <dl> 
<dt><b>file_chooser_kitty_conf</b></dt> 

</dl><p>Path to config file to use for kitty when drawing the file chooser window. Can be specified multiple times. By default, the normal kitty.conf is used. Relative paths are resolved with respect to the kitty config directory.</p> <dl> 
<dt><b>file_chooser_kitty_override</b></dt> 

</dl><p>Override individual kitty configuration options, for the file chooser window. Can be specified multiple times. Syntax: name=value. For example: <b>font_size=20</b>.</p> <h2>Author</h2>
<p>Kovid Goyal</p> <h2>Copyright</h2>
<p>2026, Kovid Goyal</p>
