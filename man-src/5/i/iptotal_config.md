---
title: "iptotal_config(5)"
name: "iptotal_config"
section: "5"
letter: "i"
url: "/docs/linux/man/5-iptotal_config/"
description: "iptotal_config – iptotal configuration file"
---

<p>iptotal_config – iptotal configuration file</p>
 <h2>SYNOPSIS</h2>
<pre><code>/etc/iptotal.cfg</code></pre><h2>DESCRIPTION</h2>
<p><b>iptotal</b> reads configuration data from /etc/iptotal.cfg (or the file specified with -c on the command line). The file contains keyword-argument pairs, one per line. Lines starting with '#' and empty lines are interpreted as comments.</p>
<p>The possible keywords and their meanings are as follows (note that keywords are case-insensitive and arguments are case-sensitive):</p>

<dl> 
<dt><b>debug</b> &lt;level&gt;</dt> 
<dd>Debug level: 0 - no debugging; 1 - summary; 3 - all packets captured. The default is 0.</dd> 
<dt><b>interface</b> &lt;interface&gt;</dt> 
<dd>Interface iptotal is to monitor. The default is eth0.</dd> 
<dt><b>filter</b> &lt;filterstr&gt;</dt> 
<dd>Use pcap filters (see tcpdump).</dd> 
<dt><b>fork</b> &lt;choice&gt;</dt> 
<dd>&quot;no&quot; to run in foreground, &quot;yes&quot; in background. The default is &quot;no&quot;.</dd> 
<dt><b>maskbits</b> &lt;maskbits&gt;</dt> 
<dd>Set number of network mask bits (1-32) for subnet traffic aggregation. Default is 24 (255.255.255.0).</dd> 
<dt><b>report</b> &lt;seconds&gt;</dt> 
<dd>Reporting period - number of seconds, default 300.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/iptotal.cfg</dt> 
<dd>File that defines the configuration used to invoke iptotal(1).  </dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Antoine Megens &lt;webmaster@dingetje.homeip.net&gt;</p>
<p>Manpage written by Millis Miller &lt;millis@faztek.org&gt;</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;webmaster@dingetje.homeip.net&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003 Free Software Foundation, Inc. <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p>iptotal(1), iptotald(8), tcpdump (1)?</p>
