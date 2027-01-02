---
title: "dnsjit.lib.ip(3)"
name: "dnsjit-lib-ip"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dnsjit-lib-ip/"
description: "dnsjit.lib.ip – IP address utility library"
---

<p>dnsjit.lib.ip – IP address utility library</p> <h2>SYNOPSIS</h2>
<pre><code>local ip = require("dnsjit.lib.ip")
print(ip.ipstring(ipv4_cdata))
print(ip.ip6string(ipv6_cdata), true)</code></pre><h2>DESCRIPTION</h2>
<p>A library to help with various IP address related tasks, such as printing them.</p> <h3>Functions</h3>
<dl> 
<dt><b>Ip.tostring</b>(ip, pretty)</dt> 
<dd>Return an IPv4 or IPv6 address as a string. If it's an IPv6 address the optional argument <i>pretty</i> is true then return an easier to read IPv6 address. Return an empty string on invalid input.</dd> 
<dt><b>Ip.ipstring</b>(ip)</dt> 
<dd>Return a IPv4 address as a string. The input is a 4-byte cdata array.</dd> 
<dt><b>Ip.ip6string</b>(ip6, pretty)</dt> 
<dd>Return the IPv6 address as a string. The input is a 16-byte cdata array. If <i>pretty</i> is true then return an easier to read IPv6 address.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dnsjit.core.object.ip</b>(3), <b>dnsjit.core.object.ip6</b>(3)</p> <h2>AUTHORS and CONTRIBUTORS</h2>
<p>Jerry Lundström (DNS-OARC), Tomáš Křížek (CZ.NIC), Petr Špaček (ISC)</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://codeberg.org/DNS-OARC/dnsjit/issues</i></p>
<p>For question and help please use:</p>

<p><i>admin@dns-oarc.net</i></p>
