---
title: "tapset::inet_sock(3)"
name: "tapset-inet_sock"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tapset-inet_sock/"
description: "tapset::inet_sock – systemtap inet_sock tapset"
---

<p>tapset::inet_sock – systemtap inet_sock tapset</p>
 <h2>DESCRIPTION</h2>
<dl> 
<dt><b>inet_get_local_port</b></dt> 
<dd>Provide local port number for a kernel socket</dd>
<dd>See <i>function::inet_get_local_port</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>inet_get_dest_port</b></dt> 
<dd>Provide remote port number for a kernel socket</dd>
<dd>See <i>function::inet_get_dest_port</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>inet_get_ip_source</b></dt> 
<dd>Provide IP source address string for a kernel socket</dd>
<dd>See <i>function::inet_get_ip_source</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>inet_get_ip_dest</b></dt> 
<dd>Provide IP destination address string for a kernel socket</dd>
<dd>See <i>function::inet_get_ip_dest</i>(3stap) <br/> for details.  </dd></dl> <h2>SEE ALSO</h2>
<p><i>function::inet_get_local_port</i>(3stap), <i>function::inet_get_dest_port</i>(3stap), <i>function::inet_get_ip_source</i>(3stap), <i>function::inet_get_ip_dest</i>(3stap), <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap)</p>
