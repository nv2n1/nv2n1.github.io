---

title: "ipcalc(1)"
name: "ipcalc"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ipcalc/"
description: "ipcalc – An IPv4 Netmask/broadcast/etc calculator"
---

<p>ipcalc – An IPv4 Netmask/broadcast/etc calculator</p> <h2>SYNOPSIS</h2>
<pre><code>ipcalc [options] ADDRESS[[/]NETMASK] [NETMASK]</code></pre><h2>DESCRIPTION</h2>
<p><b>ipcalc</b> takes an IPv4 address and netmask and calculates the resulting broadcast, network, Cisco wildcard mask, and host range. By giving a second netmask, you can design sub- and supernetworks. It is also intended to be a teaching tool and presents the results as easy-to-understand binary values.</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display help usage</dd> 
<dt><b>-n</b>, <b>--nocolor</b></dt> 
<dd>Don't display ANSI color codes</dd> 
<dt><b>-b</b>, <b>--nobinary</b></dt> 
<dd>Suppress the bitwise output</dd> 
<dt><b>-c</b>, <b>--class</b></dt> 
<dd>Just print bit-count-mask of given address</dd> 
<dt><b>-h</b>, <b>--html</b></dt> 
<dd>Display results as HTML</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Print Version</dd> 
<dt><b>-s</b>, <b>--split</b> <i>n1</i> <i>n2</i> <i>n3</i>.</dt> 
<dd>Split into networks of size n1, n2, n3</dd> 
<dt><b>-r</b>, <b>--range</b></dt> 
<dd>Deaggregate address range</dd>
</dl> <h2>EXAMPLES</h2>
<p>ipcalc 192.168.0.1/24</p>
<p>ipcalc 192.168.0.1/255.255.128.0</p>
<p>ipcalc 192.168.0.1 255.255.128.0 255.255.192.0</p>
<p>ipcalc 192.168.0.1 0.0.63.255</p>
<p>deaggregate address range</p>
<p><b>ipcalc &lt;ADDRESS1&gt; - &lt;ADDRESS2&gt;</b></p>
<p>split network to subnets where a b c fits in</p>
<p><b>ipcalc &lt;ADDRESS&gt;/&lt;NETMASK&gt; -s a b c</b></p> <h2>AUTHOR</h2><p> Written by Krischan Jodies &lt;krischan@jodies.de&gt;</p> <h2>SEE ALSO</h2>
<p><b>ipsc</b>(1) <b>gipsc</b>(1)</p>
<p>The ipcalc website: http://jodies.de/ipcalc</p>
