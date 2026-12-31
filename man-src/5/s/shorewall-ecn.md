---
title: "shorewall-ecn(5)"
name: "shorewall-ecn"
section: "5"
letter: "s"
url: "/docs/linux/man/5-shorewall-ecn/"
description: "ecn – Shorewall ECN file"
---

<p>ecn – Shorewall ECN file</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/shorewall/ecn</code></pre><h2>DESCRIPTION</h2>
<p>IPv4 only.</p>
<p>Use this file to list the destinations for which you want to disable ECN (Explicit Congestion Notification). Use of this file is deprecated in favor of ECN rules in <b>shorewall-mangle</b>[1](8).</p>
<p>The columns in the file are as follows.</p>
<p><b>INTERFACE</b> - <i>interface</i></p>
<p>Interface through which host(s) communicate with the firewall</p>
<p><b>HOST(S)</b> (Optional) - [<b>-</b>|<i>address-or-address-range</i>[<b>,</b><i>address-or-address-range</i>]...]</p>
<p>Comma-separated list of host and/or network addresses. If left empty or supplied as &quot;-&quot;, 0.0.0.0/0 is assumed. If your kernel and iptables include iprange match support then IP address ranges are also permitted.</p> <h2>FILES</h2>
<p>/etc/shorewall/ecn</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-shorewall/">shorewall</a>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>shorewall-mangle</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-mangle.html</p>
