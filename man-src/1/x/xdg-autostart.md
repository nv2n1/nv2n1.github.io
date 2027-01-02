---
title: "xdg-autostart(1)"
name: "xdg-autostart"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xdg-autostart/"
description: "xdg-autostart – auto start programs as specified by Freedesktop.org"
---

<p>xdg-autostart – auto start programs as specified by Freedesktop.org</p> <h2>SYNOPSIS</h2>
<pre><code>xdg-autostart [desktop-environment]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>xdg-autostart</b> command.</p>
<p><b>xdg-autostart</b> is a helper that runs the programs defined in <i>/etc/xdg/autostart/</i> and <i>~/.config/autostart</i> (see FreeDesktop specification for autostarted programs).</p>
<p>Add it to your ~/.openbox/autostart file and manage your session with lxsession-edit or other.</p>

<p>your computer or restart it from a simple command line.</p> <h2>OPTIONS</h2>
<dl> 
<dt>This program can be given the following parameter:</dt> 
<dd><i>desktop-environment</i> Sets your desktop name (e.g. <b>KDE</b>, <b>XFCE</b>, <b>ROX</b>...). Please refer to this table: <i>http://standards.freedesktop.org/menu-spec/latest/apb.html</i> to get the name of desktops currently supported by the Freedesktop specification. <p>By default, xdg-autostart uses Openbox as desktop name.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>obsession-logout</b>(1), <b>obsession-exit</b>(1). <br/> See the README.md for more information.</p>
