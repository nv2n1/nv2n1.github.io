---
title: "bluemon(1)"
name: "bluemon"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bluemon/"
description: "bluemon – Activate or deactivate programs based on bluetooth link quality"
---

<p>bluemon – Activate or deactivate programs based on bluetooth link quality</p> <h2>SYNOPSIS</h2>
<pre><code>bluemon [-b aa:bb:cc:dd:ee:ff] [--btid aa:bb:cc:dd:ee:ff] [-t threshold] [--threshold threshold] [-i interval] [--interval interval] [-s ] [--stdout ] [--no-syslog ] [-n ] [--no-fork ] [-v ] [--verbose ] [-d ] [--disconnect-hack ] [-q ] [--link-quality ] [-h ] [--help ] [-V ] [--version ]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>bluemon</b> command.</p>
<p><b>bluemon</b> monitors the quality of the link to a bluetooth device and emits dbus signals when it drops below a given threshold or disconnects. Used with the bluemon-client program, This can be used to perform actions like locking the terminal when you walk away from it.</p>
 <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>

<dl> 
<dt><b>-i</b> <b>--interval</b> </dt> 
<dd>The check interval, in ms.</dd> 
<dt><b>-t</b> <b>--threshold</b> </dt> 
<dd>The link quality threshold, out of 255</dd> 
<dt><b>-b</b> <b>--btid</b> </dt> 
<dd>The bluetooth ID to monitor (e.g. aa:bb:cc:dd:ee:ff). This parameter may be specified multiple times to monitor multiple devices.</dd> 
<dt><b>-s</b> <b>--stdout</b> <b>--no-syslog</b> </dt> 
<dd>Log to stdout rather than syslog</dd> 
<dt><b>-n</b> <b>--no-fork</b> </dt> 
<dd>Do not become a daemon</dd> 
<dt><b>-d</b> <b>--disconnect-hack</b> </dt> 
<dd>Enable this if your bluetooth device disconnects regularly while still in range, adds a small delay into noticing device abscence upon disconnect.</dd> 
<dt><b>-v</b> <b>--verbose</b> </dt> 
<dd>Enable verbose output</dd> 
<dt><b>-q</b> <b>--link-quality</b> </dt> 
<dd>Check for link quality to device. Default only checks for presence of connection.</dd> 
<dt><b>-h</b> <b>--help</b> </dt> 
<dd>Show summary of options.</dd> 
<dt><b>-V</b> <b>--version</b> </dt> 
<dd>print version.</dd>
</dl> <h2>SEE ALSO</h2>
<p>hcitool (1), bluemon-client(1), bluemon-query(1), bluemon-dbus(7).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Matthew Johnson &lt;debian@matthew.ath.cx&gt; for the <b>Debian</b> system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>

<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
