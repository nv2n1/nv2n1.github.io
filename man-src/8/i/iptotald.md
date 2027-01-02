---
title: "iptotald(8)"
name: "iptotald"
section: "8"
letter: "i"
url: "/docs/linux/man/8-iptotald/"
description: "iptotald – iptotal daemon"
---

<p>iptotald – iptotal daemon</p>
 <h2>SYNOPSIS</h2>
<pre><code>iptotald</code></pre><h2>DESCRIPTION</h2>
<p><b>iptotald</b> is the daemon program for iptotal.</p>
<p>iptotal is the daemon that regularly invokes iptotal(8) to monitor traffic. It is normally started at boot from /etc/rc.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>None.</dt> 

</dl> <h2>CONFIGURATION FILE</h2>
<dl> 
<dt>/etc/iptotal.conf</dt> 
<dd>File that defines the configuration used to invoke iptotal(8). See iptotal_config(5) for more details.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Antoine Megens &lt;webmaster@dingetje.homeip.net&gt;</p>
<p>Manpage written by Millis Miller &lt;millis@faztek.org&gt;</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;webmaster@dingetje.homeip.net&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003, 2004 Free Software Foundation, Inc. <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p>iptotal(1), iptotal_config(5), <a href="/docs/linux/man/1-rrdtool/">rrdtool</a>(1)?</p>
