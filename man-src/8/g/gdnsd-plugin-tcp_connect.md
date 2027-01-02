---
title: "gdnsd-plugin-tcp_connect(8)"
name: "gdnsd-plugin-tcp_connect"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gdnsd-plugin-tcp_connect/"
description: "gdnsd-plugin-tcp_connect – gdnsd TCP monitoring plugin"
---

<p>gdnsd-plugin-tcp_connect – gdnsd TCP monitoring plugin</p> <h2>SYNOPSIS</h2>
<p>Example tcp_connect service_types config:</p><pre><code>  service_types =&gt; {
    tcp9000 =&gt; {
      plugin =&gt; tcp_connect,
      port =&gt; 9000, # required
      up_thresh =&gt; 20,
      ok_thresh =&gt; 10,
      down_thresh =&gt; 10,
      interval =&gt; 10,
      timeout =&gt; 3,
    }
  }</code></pre><h2>DESCRIPTION</h2>
<p><b>gdnsd-plugin-tcp_connect</b> is a monitoring plugin that checks basic TCP connectivity to a given port. It establishes a basic TCP connection and then immediately closes without sending or receiving any data on each monitoring check.</p> <h2>PARAMETERS</h2>
<dl> 
<dt>port</dt> 
<dd>The numeric port number to connect on, required.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gdnsd.config</b>(5), <b>gdnsd.zonefile</b>(5), <b>gdnsd</b>(8)</p>
<p>The gdnsd manual.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2014 Brandon L Black &lt;blblack@gmail.com&gt;</p>
<p>This file is part of gdnsd.</p>
<p>gdnsd is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>gdnsd is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with gdnsd. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
