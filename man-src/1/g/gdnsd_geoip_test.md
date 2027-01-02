---
title: "gdnsd_geoip_test(1)"
name: "gdnsd_geoip_test"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdnsd_geoip_test/"
description: "gdnsd_geoip_test – Commandline test program for gdnsd-plugin-geoip maps"
---

<p>gdnsd_geoip_test – Commandline test program for gdnsd-plugin-geoip maps</p> <h2>SYNOPSIS</h2>
<pre><code>  gdnsd_geoip_test [-c /etc/gdnsd] [map_name addr]
    -c            gdnsd config dir, see main gdnsd(8) manpage for details
    map_name      Mapping name from geoip plugin config
    addr          Client IP address to map.</code></pre><h2>DESCRIPTION</h2>
<p>This is a simple commandline test program for &quot;gdnsd-plugin-geoip&quot; map configurations. It parses your standard gdnsd config file, extracts the relevant bits from the geoip plugin section, and processes the &quot;maps&quot; section using the same core code as the plugin itself. It then resolves the supplied IP address against the supplied map name, providing an ordered datacenter list (and edns scope netmask) result.</p>
<p>The input IP addresses on the commandline do not accept CIDR subnet information. This is intentional. Because of the method by which &quot;gdnsd-plugin-geoip&quot; builds, optimizes, and performs lookups on the internal data, the client subnet mask is irrelevant, and the response scope mask is always as specific or general as necessary. To simulate different edns input masks on the same address data, simply zero out more of the right hand bits of the address.</p>
<p>If no &quot;[map_name addr]&quot; is given on the commandline, the program enters a REPL (Read-Eval-Print Loop) mode with a prompt, allowing you to interactively enter several &quot;[map_name addr]&quot; pairs without reloading the configured database(s).</p> <h2>SEE ALSO</h2>
<p><b>gdnsd-plugin-geoip</b>(8), <b>gdnsd.config</b>(5), <b>gdnsd</b>(8)</p>
<p>The gdnsd manual.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2012 Brandon L Black &lt;blblack@gmail.com&gt;</p>
<p>This file is part of gdnsd.</p>
<p>gdnsd-plugin-geoip is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>gdnsd-plugin-geoip is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with gdnsd-plugin-geoip. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
