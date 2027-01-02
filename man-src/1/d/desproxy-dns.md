---
title: "desproxy-dns(1)"
name: "desproxy-dns"
section: "1"
letter: "d"
url: "/docs/linux/man/1-desproxy-dns/"
description: "desproxy-dns – DNS for dynamic connections"
---

<p>desproxy-dns – DNS for dynamic connections</p> <h2>SYNOPSIS</h2>
<pre><code>   desproxy-dns dns_server proxy_host proxy_port</code></pre><h2>OPTIONS</h2>
<p>None</p> <h2>DESCRIPTION</h2>
<p>If you have direct DNS access then you don't need to do anything else. You know you have direct DNS access if you can resolve host names to IP addresses.</p>
<p>NOTE: as desproxy-dns listens in port 53 (which is less than 1024) you may need administrator privileges to exec desproxy-dns (in fact if you are running UN*X, you actually have to run desproxy-dns as root).</p>
<p>OK, so you have a dns server accessible now. But your computer doesn't know anything about that. You must configure your network accordingly (again, need to be root in UN*X).</p>
<p>Edit /etc/resolv.conf and add the line &quot;nameserver 127.0.0.1&quot;. You don't have to restart anything. Just test ping and see if it works.</p> <h2>ENVIRONMENT</h2>
<p>None.</p> <h2>FILES</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><b>dnsproxy</b>(1), <b>ping</b>(1)</p> <h2>AUTHORS</h2>
<p>This manual page was written by Jari Aalto &lt;jari.aalto@cante.net&gt;, for the Debian GNU system (but may be used by others). Released under license GPL v2 or any later version.</p>
