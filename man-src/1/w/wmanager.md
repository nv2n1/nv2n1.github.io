---
title: "wmanager(1)"
name: "wmanager"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wmanager/"
description: "wmanager – choose a window manager and launch it"
---

<p><code>wmanager</code> – choose a window manager and launch it</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>wmanager</code></td> <td>[<var>OPTIONS ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>wmanager</code> program displays a choice of the window managers listed in the ~/.wmanagerrc file. When one is picked, the related command is written to standard output, intended to be used by shell scripts. If the program is exited without choosing a window manager, “-1” is written to standard output.</p>
<dl> 
<dt><code>-fg</code> <var>COLOR</var></dt> 
<dd>Set the foreground color.</dd> 
<dt><code>-bg</code> <var>COLOR</var></dt> 
<dd>Set the background color.</dd> 
<dt><code>-bg2</code> <var>COLOR</var></dt> 
<dd>Set the widget background color</dd> 
<dt><code>-di[splay]</code> <var>host:n.n</var></dt> 
<dd>Set the X display.</dd> 
<dt><code>-dn[d]</code>, <code>-nod[nd]</code></dt> 
<dd>Enable/disable drag &amp; drop, probably does nothing.</dd> 
<dt><code>-g[eometry]</code> <var>WxH+X+Y</var></dt> 
<dd>Set the window size and location.</dd> 
<dt><code>-i[conic]</code></dt> 
<dd>Start as iconified.</dd> 
<dt><code>-k[bd]</code>, <code>-nok[bd]</code></dt> 
<dd>Enable/disable keyboard support.</dd> 
<dt><code>-na[me]</code> <var>CLASSNAME</var></dt> 
<dd>Set the X window class.</dd> 
<dt><code>-s[cheme]</code> <var>SCHEME</var></dt> 
<dd>Unknown, probably does nothing useful.</dd> 
<dt><code>-ti[tle]</code> <var>WINDOWTITLE</var></dt> 
<dd>Set the window title.</dd> 
<dt><code>-to[oltips]</code>, <code>-not[ooltips]</code></dt> 
<dd>Enable/disable tooltips, probably does nothing.</dd>
</dl> <h2>EXAMPLE</h2>
<p>To start using <code>wmanager</code>, create a ~/.wmanagerrc file - generally with wmanagerrc-update(1) - and add something like the following at the end of your ~/.xsession file:</p>

<p><code>WM=&quot;$(wmanager -geometry +570+585)&quot;</code></p>
<p><code>...</code></p>
<p><code>exec $WM</code></p>
<p>See also wmanager-loop(1) for a nicer way to start <code>wmanager</code>.</p> <h2>SEE ALSO</h2>
<p>wmanager(1), wmanager-loop(1), wmanagerrc-update(1), <a href="/docs/linux/man/7-x/">X</a>(7x)</p> <h2>HISTORY</h2>
<p>The <code>wmanager</code> program was written by Meik Tessmer in 1999. This manual page was originally written in perldoc format by Tommi Virtanen in 2000, and converted to mdoc format by Peter Pentchev in 2008.</p> <h2>AUTHORS</h2>
<p>The <code>wmanager</code> program - Meik Tessmer ⟨fuller@daemogorgon.net⟩.</p>
<p>The manual page - Tommi Virtanen ⟨tv@debian.org⟩ and Peter Pentchev ⟨roam@ringlet.net⟩.</p>
