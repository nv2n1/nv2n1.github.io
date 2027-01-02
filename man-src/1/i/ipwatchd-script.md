---
title: "ipwatchd-script(1)"
name: "ipwatchd-script"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ipwatchd-script/"
description: "ipwatchd-script – User-defined script called by IPwatchD daemon when IP conflict occurs"
---

<p>ipwatchd-script – User-defined script called by IPwatchD daemon when IP conflict occurs</p> <h2>SYNOPSIS</h2>
<pre><code>ipwatchd-script device IP_address MAC_address</code></pre><h2>DESCRIPTION</h2>
<p>This script is executed by IPwatchD daemon when IP conflict occurs. It uses IPwatchD-G-Notify (if available) to display warning message in Gnome sessions. System administrator can write own script to handle IP conflicts and instruct IPwatchD daemon to use it by modification of <b>user_script</b> directive in its configuration file.</p> <h2>OPTIONS</h2>
<p>Following options are passed by IPwatchD daemon:</p>
<dl> 
<dt><b>device</b></dt> 
<dd>Name of network device in conflict.</dd> 
<dt><b>IP_address</b></dt> 
<dd>IP address in conflict.</dd> 
<dt><b>MAC_address</b></dt> 
<dd>MAC address of conflicting system.</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Jaroslav Imrich &lt;jariq@jariq.sk&gt;</p> <h2>SEE ALSO</h2>
<p><b>ipwatchd</b>(8), <b>ipwatchd.conf</b>(5), <b>ipwatchd-gnotify</b>(1)</p>
