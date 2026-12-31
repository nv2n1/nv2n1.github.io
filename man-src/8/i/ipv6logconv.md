---
title: "ipv6logconv(8)"
name: "ipv6logconv"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ipv6logconv/"
description: "ipv6logconv – HTTP server log file converter for statistics"
---

<p>ipv6logconv – HTTP server log file converter for statistics</p> <h2>SYNOPSIS</h2>
<pre><code>cat /var/log/httpd/access_log | ipv6logconv [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>This program converts IPv4/IPv6 addresses in HTTP server log files</p>
<p>The converted output can be used to create statistics with analog</p>
<p>Takes data from stdin, proceed it to stdout</p> <h2>OPTIONS</h2>
<p>General options:</p>
<dl> 
<dt><b>[-d|--debug </b><i>DEBUGVALUE</i><b>]</b></dt> 
<dd>debug value (bitwise like) can also be set by IPV6CALC_DEBUG environment value</dd> 
<dt><b>[-v|--version [-v [-v]]]</b></dt> 
<dd>version information (2 optional detail levels)</dd> 
<dt><b>[-v|--version -h]</b></dt> 
<dd>explanation of feature tokens</dd> 
<dt><b>[-V|--verbose]</b></dt> 
<dd>be more verbose</dd> 
<dt><b>[-h|--help|-?]</b></dt> 
<dd>this online help</dd>
</dl>
<p>Performance options:</p>
<dl> 
<dt><b>[-n|--nocache]</b></dt> 
<dd>disable caching</dd> 
<dt><b>[-c|--cachelimit </b><i>VALUE</i><b>]</b></dt> 
<dd>set cache limit; default: <b>20</b>, maximum: <b>200</b>.</dd>
</dl>
<p>Output options:</p>
<dl> 
<dt><b>[--out </b><i>OUTPUTTYPE</i><b>]</b></dt> 
<dd>Specify output type:</dd>
</dl> <dl> 
<dt><b>addrtype</b></dt> 
<dd>Address type</dd> 
<dt><b>ouitype</b></dt> 
<dd>OUI (IEEE) type</dd> 
<dt><b>ipv6addrtype</b></dt> 
<dd>IPv6 address type</dd> 
<dt><b>any</b></dt> 
<dd>any type</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-ipv6calc/">ipv6calc</a>(8)</p> <h2>REPORTING BUGS</h2>
<p>Report bugs via GitHub: <a href="https://github.com/pbiering/ipv6calc/issues"> <br/> https://github.com/pbiering/ipv6calc/issues</a></p>
<p>Homepage: <a href="http://www.deepspace6.net/projects/ipv6calc.html">http://www.deepspace6.net/projects/ipv6calc.html</a></p> <h2>LICENSE</h2>
<p>GPLv2</p> <h2>AUTHORS</h2>
<p>Peter Bieringer &lt;pb@bieringer.de&gt;</p>
