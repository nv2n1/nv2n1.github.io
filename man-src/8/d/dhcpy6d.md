---
title: "dhcpy6d(8)"
name: "dhcpy6d"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dhcpy6d/"
description: "dhcpy6d – MAC address aware DHCPv6 server"
---

<p>dhcpy6d – MAC address aware DHCPv6 server</p> <h2>SYNOPSIS</h2>
<pre><code>dhcpy6d [-c file] [-u user] [-g group] [-p prefix] [-r yes|no] [-d duid] [-m message] [-G]</code></pre><h2>DESCRIPTION</h2>
<p><b>dhcpy6d</b> is an open source server for DHCPv6, the DHCP protocol for IPv6.</p>
<p>Its development is driven by the need to be able to use the existing IPv4 infrastructure in coexistence with IPv6. In a dualstack scenario, the existing DHCPv4 most probably uses MAC addresses of clients to identify them. This is not intended by RFC 3315 for DHCPv6, but also not forbidden. Dhcpy6d is able to do so in local network segments and therefore offers a pragmatical method for parallel use of DHCPv4 and DHCPv6, because existing client management solutions could be used further.</p>
<p><b>dhcpy6d</b> comes with the following features:</p> <ul> <li>identifies clients by MAC address, DUID or hostname</li> <li>generates addresses randomly, by MAC address, by range, by given ID or from DNS name</li> <li>filters clients by MAC, DUID or hostname</li> <li>assigns multiple addresses per client</li> <li>allows one to organize clients in different classes</li> <li>stores leases in MySQL, PostgreSQL or SQLite database</li> <li>client information can be retrieved from MySQL or PostgreSQL database or textfile</li> <li>dynamically updates DNS (Bind)</li> <li>supports rapid commit</li> <li>listens on multiple interfaces</li>
</ul><h2>OPTIONS</h2>
<p>Most configuration is done via the configuration file.</p> <dl> 
<dt><b><b>-c, --config=&lt;configfile&gt;</b></b></dt> 
<dd>Set the configuration file to use. Default is /etc/dhcpy6d.conf.</dd> 
<dt><b><b>-u, --user=&lt;user&gt;</b></b></dt> 
<dd>Set the unprivileged user to be used.</dd> 
<dt><b><b>-g, --group=&lt;group&gt;</b></b></dt> 
<dd>Set the unprivileged group to be used.</dd> 
<dt><b><b>-r, --really-do-it=&lt;yes|no&gt;</b></b></dt> 
<dd>Really activate the DHCPv6 server. This is a precaution to prevent larger network trouble.</dd> 
<dt><b><b>-d, --duid=&lt;duid&gt;</b></b></dt> 
<dd>Set the DUID for the server. This argument is used by /etc/init.d/dhcpy6d and /lib/systemd/system/dhcpy6d.service respectively.</dd> 
<dt><b><b>-p, --prefix=&lt;prefix&gt;</b></b></dt> 
<dd>Set the prefix which will be substituted for the $prefix$ variable in address definitions. Useful for setups where the ISP uses a changing prefix.</dd> 
<dt><b><b>-G, --generate-duid</b></b></dt> 
<dd>Generate DUID to be used in config file. This argument is used to generate a DUID for /etc/default/dhcpy6d. After generation dhcpy6d exits.</dd> 
<dt><b><b>-m, --message &lt;message&gt; </b></b></dt> 
<dd>Send message to running dhcpy6d server. At the moment the only valid message is <i>&quot;prefix &lt;prefix&gt;&quot;</i>. The value of <i>&lt;prefix&gt;</i> will be used instantly where <i>$prefix$</i> is to be replaced as placeholder in address definitions. This might be of use for dynamic prefixes by ISPs, for example: <i>dhcpy6d -m &quot;prefix 2001:db8&quot;</i>.</dd>
</dl><h2>FILES</h2> <ul> <li>/etc/dhcpy6d.conf</li> <li>/etc/dhcpy6d-clients.conf</li> <li>/var/lib/dhcpy6d/</li> <li>/var/log/dhcpy6d.log</li>
</ul><h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this package; if not, write to the Free Software Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301 USA</p>
<p>On Debian systems, the full text of the GNU General Public License version 2 can be found in the file <i>/usr/share/common-licenses/GPL-2</i>.</p> <h2>SEE ALSO</h2> <ul> <li>dhcpy6d.conf(5)</li> <li>dhcpy6d-clients.conf(5)</li> <li><i>https://dhcpy6d.de</i></li> <li><i>https://github.com/HenriWahl/dhcpy6d</i></li>
</ul><h2>AUTHOR</h2>
<p>Copyright (C) 2012-2022 Henri Wahl &lt;henri@dhcpy6d.de&gt;</p> <h2>COPYRIGHT</h2>
<p>This manual page is licensed under the GPL-2 license.</p>
