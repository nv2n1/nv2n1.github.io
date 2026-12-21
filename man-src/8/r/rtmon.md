---
title: "rtmon(8)"
name: "rtmon"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rtmon/"
description: "rtmon – listens to and monitors RTnetlink"
---

<p>rtmon – listens to and monitors RTnetlink</p> <h2>SYNOPSIS</h2>
<p>rtmon [ OPTIONS ] file FILE [ all | OBJECTS ]</p><p>OPTIONS := { f[amily] { inet | inet6 | link | help } | -4 | -6 | -0 | -V[ersion] }</p><p>OBJECTS := [ link ] [ address ] [ route ]</p><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>rtmon</b> command.</p>
<p><b>rtmon</b> listens on <i>netlink</i> socket and monitors routing table changes.</p>
<p><i>rtmon</i> can be started before the first network configuration command is issued. For example if you insert:</p>
<p><b>rtmon file /var/log/rtmon.log</b></p>
<p>in a startup script, you will be able to view the full history later. Certainly, it is possible to start rtmon at any time. It prepends the history with the state snapshot dumped at the moment of starting.</p>
 <h2>OPTIONS</h2>
<p><i>rtmon supports the following options:</i></p>
<dl> 
<dt><b>-Version</b></dt> 
<dd>Print version and exit.</dd> 
<dt><b>help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>file FILE [ all | OBJECTS ]</b></dt> 
<dd>Log output to FILE. OBJECTS is the list of object types that we want to monitor. It may contain 'link', 'address', 'route' and 'all'. 'link' specifies the network device, 'address' the protocol (IP or IPv6) address on a device, 'route' the routing table entry and 'all' does what the name says.</dd> 
<dt><b>-family [ inet | inet6 | link | help ]</b></dt> 
<dd>Specify protocol family. 'inet' is IPv4, 'inet6' is IPv6, 'link' means that no networking protocol is involved and 'help' prints usage information.</dd> 
<dt><b>-4</b></dt> 
<dd>Use IPv4. Shortcut for -family inet.</dd> 
<dt><b>-6</b></dt> 
<dd>Use IPv6. Shortcut for -family inet6.</dd> 
<dt><b>-0</b></dt> 
<dd>Use a special family identifier meaning that no networking protocol is involved. Shortcut for -family link.</dd>
</dl> <h2>USAGE EXAMPLES</h2>
<dl> 
<dt><b># rtmon file /var/log/rtmon.log</b></dt> 
<dd>Log to file /var/log/rtmon.log, then run:</dd> 
<dt><b># ip monitor file /var/log/rtmon.log</b></dt> 
<dd>to display logged output from file.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ip/">ip</a></b>(8) <b><a href="/docs/linux/man/8-ip-monitor/">ip-monitor</a></b>(8)</p> <h2>AUTHOR</h2>
<p><b>rtmon</b> was written by Alexey Kuznetsov &lt;kuznet@ms2.inr.ac.ru&gt;.</p>
<p>This manual page was written by Michael Prokop &lt;mika@grml.org&gt;, for the Debian project (but may be used by others).</p>
