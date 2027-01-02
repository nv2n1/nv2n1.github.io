---
title: "miwm-session(1)"
name: "miwm-session"
section: "1"
letter: "m"
url: "/docs/linux/man/1-miwm-session/"
description: "miwm-session – Start up the MIWM window Manager"
---

<p>miwm-session – Start up the MIWM window Manager</p> <h2>SYNOPSIS</h2>
<pre><code>  miwm-session [option]</code></pre><h2>DESCRIPTION</h2>
<p>As MIWM does not have any meny by default to start external programs, this file starts by default one <b><a href="/docs/linux/man/1-x-terminal-emulator/">x-terminal-emulator</a></b>(1) program with the window manager. See section FILES.</p>
<p>This program is designed to be used by GDM (etc) from /usr/share/xsessions/miwm.desktop and therefore this program does not exit until Window Manager exists.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display brief description.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Display version information.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>None.</p> <h2>FILES</h2>
<dl> 
<dt><b>$HOME</b><b>/.miwm/session</b></dt> 
<dd>If file exists, it is executed using /bin/sh after the window manager starts. This file inhibits starting the default <b><a href="/docs/linux/man/1-x-terminal-emulator/">x-terminal-emulator</a></b>(1).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>aewm</b>(1), <b>idesk</b>(1), <b>fspanel</b>(1), <b>jwm</b>(1), <b><a href="/docs/linux/man/1-fvwm/">fvwm</a></b>(1)</p> <h2>AUTHORS</h2>
<p>Program was written by &lt;foo@example.com&gt;.</p>
<p>This manual page was written by Jari Aalto &lt;jari.aalto@cante.net&gt; for the Debian GNU system (but may be used by others). Released under license GNU GPL version 2 or (at your option) any later version. For more information about license, visit &lt;http://www.gnu.org/copyleft/gpl.html&gt;.</p>
