---
title: "dhcp-edit(8)"
name: "dhcp-edit"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dhcp-edit/"
description: "dhcp-edit – add or and remove entries to/from dhcpd.conf"
---

<p>dhcp-edit – add or and remove entries to/from dhcpd.conf</p> <h2>SYNOPSIS</h2>
<pre><code>dhcp-edit [OPTION] HOST MAC [IP]</code></pre><h2>DESCRIPTION</h2>
<p>Add a new host entry to dhcpd.conf or remove an existing entry. Additionally restart DHCP daemon.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>Dry run. Do not change files.</dd> 
<dt><b>-h</b></dt> 
<dd>Print help.</dd> 
<dt><b>-n</b></dt> 
<dd>Do not restart DHCP daemon.</dd> 
<dt><b>-p</b> PATTERN</dt> 
<dd>Add new entry before line matching PATTERN</dd> 
<dt><b>-r</b> HOST|MAC</dt> 
<dd>Remove entry contain HOST or MAC address.</dd>
</dl> <h2>EXAMPLES</h2>
<p>dhcp-edit host mac</p>

<pre>   Add entry using host and mac address using a fixed IP address. You
   have to define the IP address in /etc/hosts or similar service.
</pre>
<p>dhcp-edit host mac ip</p>

<pre>   Add entry using host and mac address using the numerical IP address.
</pre>
<p>dhcp-edit -r hostname|mac</p>

<pre>   Remove line containing this hostname or mac address.
</pre> <h2>COPYRIGHT</h2>
<p>This program is Copyright (C) 2010-2015 by Thomas Lange &lt;lange@cs.uni-koeln.de&gt;</p>
