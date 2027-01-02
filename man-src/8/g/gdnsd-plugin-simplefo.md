---
title: "gdnsd-plugin-simplefo(8)"
name: "gdnsd-plugin-simplefo"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gdnsd-plugin-simplefo/"
description: "gdnsd-plugin-simplefo – gdnsd plugin for simple primary->secondary address failover"
---

<p>gdnsd-plugin-simplefo – gdnsd plugin for simple primary-&gt;secondary address failover</p> <h2>SYNOPSIS</h2>
<p>Example gdnsd config fragment using this plugin:</p><pre><code>  plugins =&gt; {
    simplefo =&gt; {
      service_types =&gt; [ www ],
      pubwww =&gt; {
        primary =&gt; 192.0.2.1
        secondary =&gt; 192.0.2.100
      }
      www6 =&gt; {
        primary =&gt; 2001:DB8::1
        secondary =&gt; 2001:DB8::100
      }
      mixed =&gt; {
        service_types =&gt; [ www, xmpp ]
        addrs_v4 =&gt; {
          primary =&gt; 192.0.2.1
          secondary =&gt; 192.0.2.100
        }
        addrs_v6 =&gt; {
          service_types =&gt; up
          primary =&gt; 2001:DB8::1
          secondary =&gt; 2001:DB8::100
        }
      }
    }
  }</code></pre><p>Example zonefile RRs:</p><pre><code>  www 180 DYNA simplefo!pubwww
  www6 180 DYNA simplefo!www6
  mix 180 DYNA simplefo!mixed</code></pre><h2>DESCRIPTION</h2>
<p><b>gdnsd-plugin-simplefo</b> is designed to do simple active/passive failover between one primary address and one secondary address. The status of the addresses are checked with standard gdnsd &quot;service_types&quot; monitoring. If you need more than a simple two-address failover list, the &quot;metafo&quot; plugin is more appropriate.</p> <h2>TOP-LEVEL PLUGIN CONFIG</h2>
<p>At the top level of the plugin's configuration stanza, the special parameter &quot;service_types&quot; is supported. These sets the default per-resource &quot;service_types&quot; for all resources. The default default &quot;service_types&quot; is &quot;[ up ]&quot;, which simply sets them all &quot;UP&quot; statically.</p>
<p>The rest of the hash entries at the top level are the names of the resources you define. Each resource gets a configuration hash of its own for containing resource-specific address info.</p> <h2>RESOURCE CONFIG</h2>
<p>Within a resource, &quot;service_types&quot; is again supported, to set the monitored service type(s) for this specific resource.</p>
<p>If &quot;addrs_v4&quot; is defined, it must be a hash containing two keys: &quot;primary&quot; and &quot;secondary&quot;, each of which has an IPv4 string address value.</p>
<p>Similarly, if &quot;addrs_v6&quot; is defined, it must be a hash containing two keys: &quot;primary&quot; and &quot;secondary&quot;, each of which has an IPv6 string address value.</p>
<p>If neither of those two sub-stanzas is defined, you must define a single pair of &quot;primary&quot; and &quot;secondary&quot; addresses for the whole resource. These can be of either address family, so long as they are both the same family.</p>
<p>When &quot;addrs_v4&quot; and/or &quot;addrs_v6&quot; are used, &quot;service_types&quot; can also be overridden within each, for different behavior per-address-family (e.g. force one protocol always up/down).</p> <h2>OPERATIONAL MECHANICS</h2>
<p>For each address family for which you have supplied data, the following logic is applied independently:</p>
<ul> <li>First, the worst monitored state of all &quot;service_types&quot; checks for the primary address is obtained. If this state is &quot;UP&quot;, the primary address is used.</li> <li>If the primary address was &quot;DOWN&quot;, the secondary address is checked: If the secondary is &quot;UP&quot;, it will be used. If the secondary is also &quot;DOWN&quot;, then the primary is used.</li> <li>In any case other than the primary being exactly &quot;UP&quot;, the response RR-set TTL from the zonefile will be cut in half for both address families.</li>
</ul>
<p>If both &quot;primary&quot; and &quot;secondary&quot; were &quot;DOWN&quot; for <b>either</b> address family, this plugin will signal total resource failure to any upstream module (geoip or metafo). The cutting of the TTL only happens once for all address RRs, even if both families had a non-&quot;UP&quot; primary.</p> <h2>SEE ALSO</h2>
<p><b>gdnsd.config</b>(5), <b>gdnsd.zonefile</b>(5), <b>gdnsd</b>(8), <b>gdnsd-plugin-multifo</b>(8)</p>
<p>The gdnsd manual.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2012 Brandon L Black &lt;blblack@gmail.com&gt;</p>
<p>This file is part of gdnsd.</p>
<p>gdnsd is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>gdnsd is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with gdnsd. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
