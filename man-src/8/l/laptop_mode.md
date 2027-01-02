---
title: "laptop_mode(8)"
name: "laptop_mode"
section: "8"
letter: "l"
url: "/docs/linux/man/8-laptop_mode/"
description: "/usr/sbin/laptop_mode – apply laptop mode settings"
---

<p><i>/usr/sbin/laptop_mode</i> - apply laptop mode settings</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/sbin/laptop_mode [ cmd ] [ force ]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <i>/usr/sbin/laptop_mode</i> command. laptop_mode is a program that applies the settings given in the <i>/etc/laptop-mode/laptop-mode.conf</i> configuration file. The primary use is to control the laptop mode feature included in Linux kernels with versions 2.6.6 and higher, and 2.4.23 and higher. This feature increases battery life by letting your hard drive spin down. This is achieved by grouping disk write activity into &quot;chunks&quot; that are spaced at larger intervals than they normally would be. In addition to supporting the Linux kernel's laptop mode feature, <i>/usr/sbin/laptop_mode</i> also supports various power saving modules which are configured through configuration files in the <i>/etc/laptop-mode/conf.d</i> directory.</p>
<p>It is not recommended to call <i>/usr/sbin/laptop_mode</i> directly to start or stop laptop mode, except in hardware event handlers. To apply new configuration settings from <i>laptop-mode.conf</i>, call the laptop-mode service init script with the reload parameter.</p> <h2>COMMANDS</h2>
<p>Specify <b>force</b> as the second parameter to force laptop_mode to re-apply a state even if the computer is already in that state. These are the values that are allowed for <i>cmd</i> :</p>
<dl> 
<dt><b>auto</b></dt> 
<dd>Enable or disable laptop mode based on the current power state. Note that this will not do anything if the laptop-mode service has not been started!</dd> 
<dt><b>status</b></dt> 
<dd>Display a status report about everything that laptop_mode affects.</dd>
</dl> <h2>SEE ALSO</h2>
<p>laptop-mode.conf(8).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Bart Samwel (bart@samwel.tk) for the <b>Debian</b> system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
