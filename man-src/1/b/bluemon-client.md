---
title: "bluemon-client(1)"
name: "bluemon-client"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bluemon-client/"
description: "bluemon-client – Activate or deactivate programs based on bluetooth link quality"
---

<p>bluemon-client – Activate or deactivate programs based on bluetooth link quality</p> <h2>SYNOPSIS</h2>
<pre><code>bluemon-client [-u command] [--upcmd command] [-d command] [--downcmd command] [-b aa:bb:cc:dd:ee:ff] [--btid aa:bb:cc:dd:ee:ff] [-v ] [--verbose ] [-p ] [--protect ] [-h ] [--help ] [-V ] [--version ]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>bluemon-client</b> command.</p>
<p><b>bluemon-client</b> listens for events from the bluemon daemon and can start or stop programs when the given device is connected or disconnected. This can be used to perform actions like locking the terminal when you walk away from it.</p>
 <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>

<dl> 
<dt><b>-u</b> <b>--upcmd</b> </dt> 
<dd>The command to be run when the device is connected.</dd> 
<dt><b>-d</b> <b>--downcmd</b> </dt> 
<dd>The command to be run when the device is disconnected.</dd> 
<dt><b>-b</b> <b>--btid</b> </dt> 
<dd>The bluetooth ID to monitor (e.g. aa:bb:cc:dd:ee:ff)</dd> 
<dt><b>-p</b> <b>--protect</b> </dt> 
<dd>Try and protect against spoofing on the DBUS. Requires signals to come from a process owned by the root user.</dd> 
<dt><b>-v</b> <b>--verbose</b> </dt> 
<dd>Enable verbose output</dd> 
<dt><b>-h</b> <b>--help</b> </dt> 
<dd>Show summary of options.</dd> 
<dt><b>-V</b> <b>--version</b> </dt> 
<dd>Print version</dd>
</dl> <h2>SEE ALSO</h2>
<p>bluemon (1), bluemon-query(1), bluemon-dbus(7).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Matthew Johnson &lt;debian@matthew.ath.cx&gt; for the <b>Debian</b> system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>

<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
