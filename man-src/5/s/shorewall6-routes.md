---
title: "shorewall6-routes(5)"
name: "shorewall6-routes"
section: "5"
letter: "s"
url: "/docs/linux/man/5-shorewall6-routes/"
description: "routes – Shorewall file"
---

<p>routes – Shorewall file</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/shorewall[6]/routes</code></pre><h2>DESCRIPTION</h2>
<p>This file was added in Shorewall 4.4.15 and is used to define routes to be added to provider routing tables.</p>
<p>The columns in the file are as follows.</p>
<p><b>PROVIDER</b></p>
<p>The name or number of a provider defined in <b>shorewall-providers</b>[1] (5). Beginning with Shorewall 4.5.14, you may also enter <b>main</b> in this column to add routes to the main routing table.</p>
<p><b>DEST</b></p>
<p>Destination host address or network address.</p>
<p><b>GATEWAY</b> (Optional)</p>
<p>If specified, gives the IP address of the gateway to the DEST.</p><p>Beginning with Shorewall 4.5.14, you may specify <b>blackhole</b> in this column to create a blackhole route.</p>
<p>Beginning with Shorewall 4.5.15, you may specify <b>prohibit</b> or <b>unreachable</b> in this column to create a prohibit or unreachable route respectively.</p> <p><b>DEVICE</b> (Optional)</p>
<p>Specifies the device route. If neither DEVICE nor GATEWAY is given, then the INTERFACE specified for the PROVIDER in <b>shorewall-providers</b>[1] (5). This column must be omitted if <b>blackhole</b>, <b>prohibit</b> or <b>unreachable</b> is specified in the GATEWAY column.</p>
<p><b>OPTIONS</b> (Optional)</p>
<p>Added in Shorewall 5.0.2.</p><p>Allowed options are:</p>
<p><b>persistent</b></p>
<p>If specified, the route remains in the provider's routing table even when the provider is disabled.</p> <h2>FILES</h2>
<p>/etc/shorewall/routes</p>
<p>/etc/shorewall6/routes</p> <h2>SEE ALSO</h2>
<p><b>https://shorewall.org/configuration_file_basics.htm#Pairs</b>[2]</p>
<p><a href="/docs/linux/man/8-shorewall/">shorewall</a>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>shorewall-providers</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-providers.html</p>
<dl> 
<dt> 2.</dt> 
<dd>https://shorewall.org/configuration_file_basics.htm#Pairs</dd>
</dl>
<p>https://shorewall.org/configuration_file_basics.htm#Pairs</p>
