---
title: "gdnsd-plugin-reflect(8)"
name: "gdnsd-plugin-reflect"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gdnsd-plugin-reflect/"
description: "gdnsd-plugin-reflect – gdnsd cache reflector plugin"
---

<p>gdnsd-plugin-reflect – gdnsd cache reflector plugin</p> <h2>SYNOPSIS</h2>
<p>Zonefile RRs using reflect resolution</p><pre><code>  reflect      10 DYNA reflect
  reflect-dns  10 DYNA reflect!dns
  reflect-edns 10 DYNA reflect!edns
  reflect-both 10 DYNA reflect!both
  reflect-best 10 DYNA reflect!best</code></pre><h2>DESCRIPTION</h2>
<p><b>gdnsd-plugin-reflect</b> is a resolution plugin that acts as a live debugging tool. It reflects a view of the client's network address back in the response in the form of &quot;A&quot; or &quot;AAAA&quot; RRs. It can be used with both &quot;DYNA&quot; and &quot;DYNC&quot; RRs, and will return address data in both cases.</p>
<p>The plugin can operate in one of four modes named &quot;dns&quot;, &quot;edns&quot;, &quot;both&quot;, and &quot;best&quot;, which can be selected by using the mode name as a resource name in the zonefile, as shown in the example above. The default mode is &quot;best&quot;. The modes operate as follows:</p>
<dl> 
<dt>dns</dt> 
<dd>In the &quot;dns&quot; mode, the address in the response is always the source IP address of the request as seen by gdnsd. Note that this is generally the public address of a central cache/resolver server rather than the end-user client itself.</dd> 
<dt>edns</dt> 
<dd>In the &quot;edns&quot; mode, the address in the response is the address sent by the client in the &quot;edns-client-subnet&quot; option. If the client did not send such an option, the IPv4 address 0.0.0.0 is returned.</dd> 
<dt>both</dt> 
<dd>In the &quot;both&quot; mode, both of the above results are returned in the same response, but there is no artificial 0.0.0.0 added if no &quot;edns-client-subnet&quot; option was available.</dd> 
<dt>best</dt> 
<dd>In the &quot;best&quot; (default) mode, if the &quot;edns-client-subnet&quot; option was specified its data is returned as in the &quot;edns&quot; case, otherwise the source IP address is returned as in the &quot;dns&quot; case.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gdnsd.config</b>(5), <b>gdnsd.zonefile</b>(5), <b>gdnsd</b>(8)</p>
<p>The gdnsd manual.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2014 Brandon L Black &lt;blblack@gmail.com&gt;</p>
<p>This file is part of gdnsd.</p>
<p>gdnsd is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>gdnsd is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with gdnsd. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
