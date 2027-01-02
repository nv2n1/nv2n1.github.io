---
title: "arno-fwfilter(1)"
name: "arno-fwfilter"
section: "1"
letter: "a"
url: "/docs/linux/man/1-arno-fwfilter/"
description: "arno-fwfilter – a filter script to make iptables firewall logs more readable for humans"
---

<p>arno-fwfilter – a filter script to make iptables firewall logs more readable for humans</p> <h2>SYNOPSIS</h2>
<pre><code>arno-fwfilter [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>arno-fwfilter</b> is a pipe filter script to make the firewall-log better readable. Some usage examples are:</p>
<dl> 
<dt>Static firewall log filtering:</dt> 
<dd>arno-fwfilter &lt; logfile</dd> 
<dt>Realtime firewall logging on tty10:</dt> 
<dd>tail --follow &lt;logfile&gt; | arno-fwfilter &gt;/dev/tty10 &amp;</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b>, <b>-h</b></dt> 
<dd>Print the available options.</dd> 
<dt><b>--no-resolve</b>, <b>-r</b></dt> 
<dd>Disable resolving of IPs to names.</dd> 
<dt><b>--html-output</b>, <b>-o</b></dt> 
<dd>Use basic HTML to format the output.</dd> 
<dt><b>--no-locations</b>, <b>-l</b></dt> 
<dd>Disable to (try to) obtain the IP's geographical location. By default, http://www.hostip.info/ is visited to get this information.</dd> 
<dt><b>--no-colors</b>, <b>-c</b></dt> 
<dd>Disable the use of colors in the output.</dd> 
<dt><b>--single-line</b>, <b>-s</b></dt> 
<dd>Put all information about an event in a single line</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8)<b>,</b> <b>arno-iptables-firewall</b>(8)</p>
<p>The <i>https://github.com/arno-iptables-firewall/aif</i> web site.</p> <h2>AUTHOR</h2>
<p><b>arno-fwfilter</b> was written by Arno van Amersfoort &lt;arnova@rocky.eld.leidenuniv.nl&gt;.</p>
<p>This manual page was written by Michael Hanke &lt;michael.hanke@gmail.com&gt;, for the Debian project (but may be used by others).</p>
