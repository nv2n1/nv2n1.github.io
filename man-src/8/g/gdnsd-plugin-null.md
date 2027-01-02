---
title: "gdnsd-plugin-null(8)"
name: "gdnsd-plugin-null"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gdnsd-plugin-null/"
description: "gdnsd-plugin-null – gdnsd null plugin"
---

<p>gdnsd-plugin-null – gdnsd null plugin</p> <h2>SYNOPSIS</h2>
<p>Example null service_types config:</p><pre><code>  service_types =&gt; {
    my_null_mon =&gt; {
      plugin =&gt; null,
      # ... other generic service_type params
    }
  }</code></pre><p>Zonefile RRs using null resolution</p><pre><code>  foo 300 DYNA null
  bar 300 DYNC null!whatever</code></pre><h2>DESCRIPTION</h2>
<p><b>gdnsd-plugin-null</b> exists mostly as an example of the minimum possible plugin of both types. It is simultaneously both a monitoring plugin and a resolution plugin.</p>
<p>When used as a resolution plugin in &quot;DNYA&quot; or &quot;DYNC&quot; RRs, it ignores any resource name provided. It always returns the IPv4 address 0.0.0.0 and the IPv6 address &quot;::&quot;.</p>
<p>When used as a monitoring plugin by defining a service_type as shown in the example above it emulates the behavior of a real monitoring plugin (updating at correct intervals, etc) but sends a &quot;DOWN&quot; result at every monitoring check interval without actually checking anything.</p> <h2>SEE ALSO</h2>
<p><b>gdnsd.config</b>(5), <b>gdnsd.zonefile</b>(5), <b>gdnsd</b>(8)</p>
<p>The gdnsd manual.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2014 Brandon L Black &lt;blblack@gmail.com&gt;</p>
<p>This file is part of gdnsd.</p>
<p>gdnsd is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>gdnsd is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with gdnsd. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
