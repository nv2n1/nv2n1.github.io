---
title: "iptotal(8)"
name: "iptotal"
section: "8"
letter: "i"
url: "/docs/linux/man/8-iptotal/"
description: "iptotal – IP Traffic-based monitor, not requiring SNMP"
---

<p>iptotal – IP Traffic-based monitor, not requiring SNMP</p>
 <h2>SYNOPSIS</h2>
<pre><code>iptotal [OPTS] &lt;interface&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>iptotal</b> listens to a network interface in non-promiscuous mode, and measures IP bandwidth usage. After the specified number of seconds, the average throughput is printed as total, input and output usage.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b> &lt;filename&gt;</dt> 
<dd>Read configuration file. Default is /etc/iptotal.cfg.</dd> 
<dt><b>-C</b></dt> 
<dd>Ignore configuration file.</dd> 
<dt><b>-d</b> &lt;level&gt;</dt> 
<dd>Debug level: 0 - no debugging; 1 - summary; 3 - all packets captured.</dd> 
<dt><b>-f</b> &lt;filterstr&gt;</dt> 
<dd>Use pcap filters (see tcpdump).</dd> 
<dt><b>-F</b></dt> 
<dd>Fork and run in background.</dd> 
<dt><b>-h</b></dt> 
<dd>Print help.</dd> 
<dt><b>-m</b> &lt;maskbits&gt;</dt> 
<dd>Set number of network mask bits (1-32) for subnet traffic aggregation. Default is 24 (255.255.255.0).</dd> 
<dt><b>-P</b></dt> 
<dd>Use promiscuous mode on network interface.</dd> 
<dt><b>-r</b> &lt;seconds&gt;</dt> 
<dd>Reporting period - number of seconds, default 300.</dd> 
<dt><b>-v</b></dt> 
<dd>Print version.  </dd>
</dl> <h2>CONFIGURATION FILE</h2>
<dl> 
<dt>/etc/iptotal.cfg</dt> 
<dd>File that defines the default configuration used. See iptotal_config(5) for more details.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Antoine Megens &lt;webmaster@dingetje.homeip.net&gt;</p>
<p>Manpage written by Millis Miller &lt;millis@faztek.org&gt;</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;webmaster@dingetje.homeip.net&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003, 2004 Free Software Foundation, Inc. <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p>iptotal_config(5), iptotald(8), tcpdump(1)?</p>
