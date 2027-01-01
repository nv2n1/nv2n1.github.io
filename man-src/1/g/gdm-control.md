---
title: "gdm-control(1)"
name: "gdm-control"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdm-control/"
description: "Openbox – standards compliant, fast, light-weight, extensible window manager."
---

<p>Openbox – standards compliant, fast, light-weight, extensible window manager.</p> <h2>SYNOPSIS</h2>
<pre><code>gdm-control &lt;option&gt;</code></pre><h2>DESCRIPTION</h2>
<p>gdm-control lets you control gdm from within an X session. It enables you to change GDM's behaviour for when you end the current sesson. For instance, you can tell GDM to reboot, and then immediately log out of the current session, and the computer will be rebooted.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display some help and exit.</dd> 
<dt><b>--none</b></dt> 
<dd>Do nothing special when the current session ends.</dd> 
<dt><b>--shutdown</b></dt> 
<dd>Shutdown the computer when the current session ends.</dd> 
<dt><b>--reboot</b></dt> 
<dd>eboot the computer when the current session ends.</dd> 
<dt><b>--suspend</b></dt> 
<dd>Suspend the computer when the current session ends.</dd> 
<dt><b>--switch-user</b></dt> 
<dd>Log in as a new user (this works immediately).</dd>
</dl> <h2>AUTHORS</h2>
<p>Openbox was written by Mikael Magnusson &lt;mangosoft@comhem.se&gt; and Dana Jansens &lt;danakj@orodu.net&gt;, aided by several contributors; for a full list read the file AUTHORS.</p>
<p>This manual page was written by Nico Golde &lt;nion@debian.org&gt;</p> <h2>COPYRIGHT</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>On Debian GNU/Linux systems, the complete text of the GNU General Public License can be found in `/usr/share/common-licenses/GPL'.</p>
