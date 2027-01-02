---
title: "nicinfo(1)"
name: "nicinfo"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nicinfo/"
description: "nicinfo – print information about network interfaces"
---

<p>nicinfo – print information about network interfaces</p> <h2>SYNOPSIS</h2>
<pre><code>  nicinfo [ --ethernet ] [ --wifi ] [ --iface &lt;iface&gt; ]</code></pre><h2>DESCRIPTION</h2>
<p>This script detects network interfaces present in system and prints out driver, interface type, bus, mac address and a description for each interface.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--iface</b> &lt;iface&gt;</dt> 
<dd>Detect and print information for the interface with kernel name &lt;iface&gt;. Exmaples of &lt;iface&gt; are &quot;eth0&quot;, &quot;ath0&quot; and &quot;wlan0&quot;.</dd> 
<dt><b>--ethernet</b></dt> 
<dd>Detect only ethernet devices, not wirless.</dd> 
<dt><b>--wifi</b></dt> 
<dd>Detect only wireless devices, not ethernet.</dd>
</dl> <h2>AUTHOR</h2>
<p>Kel Modderman, &lt;kel@otaku42.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2007 - 2010 by Kel Modderman</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this package; if not, see &lt;http://www.gnu.org/licenses&gt;</p>
<p>On Debian GNU/Linux systems, the text of the GPL-2 license can be found in /usr/share/common-licenses/GPL-2.</p>
