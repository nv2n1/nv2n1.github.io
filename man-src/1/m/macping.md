---
title: "macping(1)"
name: "macping"
section: "1"
letter: "m"
url: "/docs/linux/man/1-macping/"
description: "macping – A tool for pinging other RouterOS or mactelnetd devices"
---

<p>macping – A tool for pinging other RouterOS or mactelnetd devices</p> <h2>SYNOPSIS</h2>
<pre><code>mactelnet [options] &lt;MAC-Address|hostname&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This tool enables you to ping other RouterOS or MAC-Telnetd enabled devices. You can ping either a hostname or a MAC address. If specified, the hostname (identity) will be looked up via MNDP discovery.</p> <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax. A summary of options is included below.</p>
<dl> 
<dt><b>-f</b></dt> 
<dd>Fast mode, do not wait before sending next ping request. The next ping will be sent immediately when the last ping is received. This cannot be used with <b>-c 0</b></dd> 
<dt><b>-s</b></dt> 
<dd>Specify the amount of bytes to send in each ping packet, up to ~1400 bytes.</dd> 
<dt><b>-c</b></dt> 
<dd>Number of packets to send before exiting. A value of <b>0</b> means unlimited packets and the tool must be exited with Control + C.</dd> 
<dt><b>-h</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-v</b></dt> 
<dd>Show version of program.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>mndp</b>(1), <b>mactelnet</b>(1), <b>mactelnetd</b>(8).</p> <h2>AUTHOR</h2>
<p>macping was written by Håkon Nessjøen &lt;haakon.nessjoen@gmail.com&gt;.</p>
<p>This manual page was written by Håkon Nessjøen &lt;haakon.nessjoen@gmail.com&gt;, for the Debian project (and may be used by others).</p>
