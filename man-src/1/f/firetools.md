---
title: "firetools(1)"
name: "firetools"
section: "1"
letter: "f"
url: "/docs/linux/man/1-firetools/"
description: "Firetools – Graphical tools collection for Firejail security sandbox"
---

<p>Firetools – Graphical tools collection for Firejail security sandbox</p> <h2>SYNOPSIS</h2>
<pre><code>firetools [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Firetools is a GUI application for Firejail. It offers a system tray launcher for sandboxed apps, sandbox editing, management, and statistics. The software package also includes a sandbox configuration wizard, firejail-ui.</p>
<p>The list of applications recognized automatically by Firetools is stored in /usr/lib/firetools/applist. To add more applications to the list drop a similar file in your home directory in ~/.config/firetools/uiapps.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--autostart</b></dt> 
<dd>Configure firetools to run automatically in system tray when X11 session is started.</dd> 
<dt><b>--debug</b></dt> 
<dd>Print debug messages.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Print options end exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Print software version and exit.  </dd>
</dl> <h2>CONFIGURATION</h2>
<p>/usr/lib/firetools/uiapps file contains the default list of applications recognized by default. The user can add more applications by creating a simillar file in ~/.config/firetools/uiapps in user home directory. Each line describes an application as follows:</p>

<p>executable; description; icon; (optional) firejail command</p>
<p>Some examples:</p>

<p>inkscape;Inkscape SVG Editor;inkscape
<br/>
calibre;eBook Reader;/usr/share/calibre/images/lt.png
<br/>
mpv;MPV;mpv;firejail mpv --player-operation-mode=pseudo-gui
</p>
 <h2>ABOUT FIREJAIL</h2>
<p>Firejail is a SUID sandbox program that reduces the risk of security breaches by restricting the running environment of untrusted applications using Linux namespaces, seccomp-bpf and Linux capabilities. It allows a process and all its descendants to have their own private view of the globally shared kernel resources, such as the network stack, process table, mount table. Firejail can work in a SELinux or AppArmor environment, and it is integrated with Linux Control Groups.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>Homepage: http://firejail.wordpress.com</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-firejail/">firejail</a>(1), firejail-ui(1),</p>
