---
title: "dhcpy6d-clients.conf(5)"
name: "dhcpy6d-clients-conf"
section: "5"
letter: "d"
url: "/docs/linux/man/5-dhcpy6d-clients-conf/"
description: "dhcpy6d-clients.conf – Clients configuration file for DHCPv6 server dhcpy6d"
---

<p>dhcpy6d-clients.conf – Clients configuration file for DHCPv6 server dhcpy6d</p> <h2>DESCRIPTION</h2>
<p>This file contains all client configuration data if these options are set in <b>dhcpy6d.conf</b>:</p>
<p><b>store_config = file</b></p>
<p>and</p>
<p><b>store_file_config = /path/to/dhcpy6d-clients.conf</b></p>
<p>An alternative method to store client configuration is using database storage with SQLite or MySQLor PostgreSQL databases. Further details are available at <i>https://dhcpy6d.de/documentation/config</i>.</p>
<p>This file follows RFC 822 style parsed by Python ConfigParser module.</p>
<p>Some options allow multiple values. These have to be separated by spaces.</p> <h2>CLIENT SECTIONS</h2> <dl> 
<dt><b><b>[host_name]</b></b></dt> 
<dd>Every client is configured in one section. It might have multiple attributes which are necessary depending on the configured <b>identification</b> and general address settings from <i>dhcpy6d.conf</i>.</dd>
</dl><h2>CLIENT ATTRIBUTES</h2>
<p>Every client section contains several attributes. <b>hostname</b> and <b>class</b> are mandatory. A third one should match at least one of the <b>identification</b> attributes configured in <i>dhcpy6d.conf</i>.</p>
<p>Both of the following 2 attributes are necessary - the <b>class</b> and at least one of the others.</p> <h3>Mandatory client attribute 'class'</h3> <dl> 
<dt><b><b>class = &lt;class&gt;</b></b></dt> 
<dd>Every client needs a class. If a client is identified, it depends from its class, which addresses it will get. This relation is configured in <i>dhcpy6d.conf</i>.</dd>
</dl><h3>Semi-mandatory client attributes</h3>
<p>Depending on <b>identification</b> in <i>dhcpy6d.conf</i> clients need to have the corresponding attributes. At least one of them is needed.</p> <dl> 
<dt><b><b>mac = &lt;mac-address&gt;</b></b></dt> 
<dd>The MAC address of the Link Local Address of the client DHCPv6 request, formatted like the most usual 01:02:03:04:05:06.</dd> 
<dt><b><b>duid = &lt;duid&gt;</b></b></dt> 
<dd>The DUID of the client which comes with the DHCPv6 request message. No hex and \ needed, just like for example 000100011234567890abcdef1234 .</dd> 
<dt><b><b>hostname = &lt;hostname&gt;</b></b></dt> 
<dd>The client non-FQDN hostname. It will be used for dynamic DNS updates.</dd>
</dl><h3>Extra attributes</h3>
<p>These attributes do not serve for identification of a client but for appropriate address generation.</p> <dl> 
<dt><b><b>id = &lt;id&gt;</b> <b>id</b></b></dt> 
<dd>has to be a hex number in the range 0-FFFF. The client ID from this directive will be inserted in the <i>address pattern</i> of category <b>id</b> instead of the <b>$id$</b> placeholder.</dd> 
<dt><b><b>address = &lt;address&gt; [&lt;address&gt; ...]</b></b></dt> 
<dd>Addresses configured here will be sent to a client in addition to the ones it gets due to its class. Might be useful for some extra static address definitions.</dd> 
<dt><b><b>prefix = &lt;prefix&gt; [&lt;prefix&gt; ...]</b></b></dt> 
<dd>Prefix configured here will be sent to client in addition to the ones it gets due to its class.</dd>
</dl><h2>EXAMPLES</h2>
<p>The next lines contain some example client definitions:</p>
<pre>[client1]
hostname = client1
mac = 01:01:01:01:01:01
class = valid_client</pre>

<pre>[client2]
hostname = client2
mac = 02:02:02:02:02:02
class = invalid_client</pre>

<pre>[client3]
hostname = client3
duid = 000100011234567890abcdef1234
class = valid_client
address = 2001:db8::babe:1</pre>

<pre>[client4]
hostname = client4
mac = 04:04:04:04:04:04
id = 1234
class = valid_client</pre>

<pre>[client5]
hostname = client5
mac = 01:01:01:01:01:02
class = valid_client
prefix = 2001:db8::/48</pre>
 <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this package; if not, write to the Free Software Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301 USA</p>
<p>On Debian systems, the full text of the GNU General Public License version 2 can be found in the file <i>/usr/share/common-licenses/GPL-2</i>.</p> <h2>SEE ALSO</h2> <ul> <li>dhcpy6d(8)</li> <li>dhcpy6d.conf(5)</li> <li><i>https://dhcpy6d.de</i></li> <li><i>https://github.com/HenriWahl/dhcpy6d</i></li>
</ul><h2>AUTHOR</h2>
<p>Copyright (C) 2012-2022 Henri Wahl &lt;h.wahl@dhcpy6d.de&gt;</p> <h2>COPYRIGHT</h2>
<p>This manual page is licensed under the GPL-2 license.</p>
