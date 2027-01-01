---

title: "gnome-shell(1)"
name: "gnome-shell"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnome-shell/"
description: "gnome-shell – Graphical shell for the GNOME desktop"
---

<p>gnome-shell - Graphical shell for the GNOME desktop</p> <h2>SYNOPSIS</h2>
<pre><code>gnome-shell [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p>GNOME shell provides core user interface functions for the GNOME 3 desktop, like switching to windows and launching applications. GNOME shell takes advantage of the capabilities of modern graphics hardware and introduces innovative user interface concepts to provide a visually attractive and easy to use experience.</p>
<p>gnome-shell is a required component of the GNOME desktop, i.e. it is listed in the RequiredComponents field of /usr/share/gnome-session/sessions/gnome.session. It is started in the window manager phase of the session.</p> <h2>OPTIONS</h2>
<p><b>--wayland</b></p> <p>Run as a wayland compositor</p><p><b>--display-server</b></p> <p>Run as a full display server, rather than nested</p><p><b>--no-x11</b></p> <p>Run wayland compositor without starting Xwayland</p><p><b>--wayland-display</b>=<i>DISPLAY</i></p> <p>Wayland display name to use</p><p><b>--mode=MODE</b></p> <p>Use a specific mode, e.g. &quot;gdm&quot; for login screen</p><p><b>--list-modes</b></p> <p>List possible modes and exit</p><p><b>--version</b></p> <p>Print version and exit</p><p><b>--help</b></p> <p>Display help and exit</p><h2>FILES</h2>
<p>/usr/share/gnome-session/sessions/gnome.session, /usr/share/applications/org.gnome.Shell.desktop.</p> <h2>BUGS</h2>
<p>The bug tracker can be reached by visiting the website &lt;https://gitlab.gnome.org/GNOME/gnome-shell/issues&gt;. Before sending a bug report, please verify that you have the latest version of gnome-shell. Many bugs (major and minor) are fixed at each release, and if yours is out of date, the problem may already have been solved.</p> <h2>ADDITIONAL INFORMATION</h2>
<p>For further information, visit the website &lt;https://gitlab.gnome.org/GNOME/gnome-shell/-/blob/main/README.md&gt;.</p>
