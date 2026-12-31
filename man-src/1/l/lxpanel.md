---
title: "lxpanel(1)"
name: "lxpanel"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lxpanel/"
description: "lxpanel – a lightweight GTK2-based panel for the LXDE desktop."
---

<p>lxpanel – a lightweight GTK2-based panel for the LXDE desktop.</p> <h2>SYNOPSIS</h2>
<pre><code>lxpanel [ options ]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>lxpanel</b> command.</p>
<p><b>lxpanel</b> is a program that provides a panel for the desktop, usually for LXDE. It is a lightweight GTK+ 2.x based desktop panel.</p>
<p><b>Features</b></p>

<p>•User-friendly application menu automatically generated from .desktop files on the system.</p>

<p>•Launcher bar (small icons clicked to launch apps)</p>

<p>•Task bar supporting ICCCM/EWMH `urgency' hint (Pidgin IM windows can flash on new incoming messages)</p>

<p>•Notification area (system tray)</p>

<p>•Digital clock</p>

<p>•Run dialog (type command to run, without opening a terminal )</p>

<p>•Net status icon plug-in (optional)</p>

<p>•Volume control plug-in (optional)</p>

<p>•lxpanelctl, an external controller lets you control lxpanel in other programs. For example, &quot;lxpanelctl run&quot; will show the Run dialog in lxpanel, and &quot;lxpanelctl menu&quot; will show the application menu. This is useful in key bindings provided by window managers.</p>
 <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<p><b>-h</b> <b>--help</b></p>
<p>Print help on the options.</p>
<p><b>-v</b> <b>--version</b></p>
<p>Print the program version.</p>
<p><b>-p </b><b></b><i>NAME</i>, <b>--profile </b><b></b><i>NAME</i></p>
<p>Set the profile to be loaded.</p> <h2>FILES</h2>
<p>~/.config/lxpanel/<i>PROFILE</i>/</p>
<p>config files directory, can be edited by preference dialog.</p>
<p>~/.config/lxpanel/<i>PROFILE</i>/gtkrc</p>
<p>optional GTK+ 2.0 RC file to alterate appearance, can be used to create custom panel style.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lxpanelctl/">lxpanelctl</a></b>(1)</p> <h2>AUTHOR</h2>
<p>The <b>lxpanel</b> is written by great LXDE developers team under lead of Hong Jen Yee (PCMan) since 2006.</p>
<p>This manual page was written by paulliu (<b>Ying-Chun Liu</b>) &lt;grandpaul@gmail.com&gt; for the Debian system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL-2.</p>
<p>Updated by Andriy Grytsenko (LStranger).</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2008 paulliu <br/> Copyright © 2016 LStranger</p>
