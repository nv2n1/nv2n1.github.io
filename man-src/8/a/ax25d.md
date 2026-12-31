---
title: "ax25d(8)"
name: "ax25d"
section: "8"
letter: "a"
url: "/docs/linux/man/8-ax25d/"
description: "ax25d – General purpose AX.25, NET/ROM and Rose daemon"
---

<p>ax25d – General purpose AX.25, NET/ROM and Rose daemon</p> <h2>SYNOPSIS</h2>
<pre><code>ax25d [-v] [-c altconffile] [-l]</code></pre><h2>DESCRIPTION</h2>
<p><b>Ax25d</b> is a general purpose server daemon that listens on a number of AX.25, NET/ROM and Rose ports and offers different services depending upon port, callsign and other parameters. <b>Ax25d</b> is driven by a complex configuration file, a full description of which may be found in another manual page.</p>
<p><b>AX25d</b> has the facility to log information about incoming connections to the system log file. By default no logging is done. When <b>ax25d</b> is running, and a change in the configuration file is made, <b>ax25d</b> can be forced to re-read its configuration file by sending it a SIGHUP.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c altconffile</b></dt> 
<dd>Specifies an alternate configuration file name.</dd> 
<dt><b>-l</b></dt> 
<dd>Specifies that messages should be logged into the system log file. By default no messages are logged.</dd> 
<dt><b>-v</b></dt> 
<dd>Display the version.</dd>
</dl> <h2>FILES</h2>
<p>/etc/ax25/ax25d.conf</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-kill/">kill</a></b>(1), <b><a href="/docs/linux/man/4-ax25/">ax25</a></b>(4), <b>ax25wrapper</b>(8), <b><a href="/docs/linux/man/4-netrom/">netrom</a></b>(4), <b><a href="/docs/linux/man/4-rose/">rose</a></b>(4), <b>ax25d.conf</b>(5).</p> <h2>AUTHOR</h2>
<p>Darryl Miles G7LED &lt;dlm@frink.demon.co.uk&gt; <br/> Jonathan Naylor G4KLX &lt;g4klx@g4klx.demon.co.uk&gt;</p>
