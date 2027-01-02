---
title: "gdnsd-plugin-multifo(8)"
name: "gdnsd-plugin-multifo"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gdnsd-plugin-multifo/"
description: "gdnsd-plugin-multifo – gdnsd plugin for multi-address, all-active failover groups"
---

<p>gdnsd-plugin-multifo – gdnsd plugin for multi-address, all-active failover groups</p> <h2>SYNOPSIS</h2>
<p>Example plugin config:</p><pre><code>  plugins =&gt; {
    multifo =&gt; {
      up_thresh =&gt; 0.3
      service_types =&gt; up,
      v4www =&gt; {
        lb01 =&gt; 192.0.2.200,
        lb02 =&gt; 192.0.2.201,
        lb03 =&gt; 192.0.2.202,
      }
      v6smtp =&gt; {
        service_types =&gt; [ smtp ],
        up_thresh =&gt; 0.1,
        lb01_v6 =&gt; 2001:DB8::1,
        lb02_v6 =&gt; 2001:DB8::2,
        lb03_v6 =&gt; 2001:DB8::3,
      }
      pubwww =&gt; {
        up_thresh =&gt; 0.5
        service_types =&gt; corpwww_type
        addrs_v4 =&gt; [ 192.0.2.100, 192.0.2.101, 192.0.2.102 ]
        addrs_v6 =&gt; {
          service_types =&gt; [ up ],
          up_thresh =&gt; 0.7
          lb01_v6 =&gt; 2001:DB8::1,
          lb02_v6 =&gt; 2001:DB8::2,
          lb03_v6 =&gt; 2001:DB8::3,
        }
      }
    }
  }</code></pre><p>Example zonefile RRs:</p><pre><code>  web4 180 DYNA multifo!v4www
  smtp 180 DYNA multifo!v6smtp
  www 180 DYNA multifo!pubwww</code></pre><h2>DESCRIPTION</h2>
<p><b>gdnsd-plugin-multifo</b> is designed to do multi-address all-active failover grouping. Basically, for each configured resource name, you supply a labeled list of addresses. multifo monitors these addresses according to &quot;service_types&quot;, and answers &quot;DYNA&quot; address queries using the non-&quot;DOWN&quot; subset. The core gdnsd code will round-robin rotate the records on the way out, as it does for all address RR-sets.</p> <h2>TOP-LEVEL PLUGIN CONFIG</h2>
<p>At the top level of the plugin's configuration stanza, three special parameters &quot;up_thresh&quot;, &quot;service_types&quot;, and &quot;ignore_health&quot; are supported. These set default per-resource options of the same name for any resources which do not define them explicitly.</p>
<p>The rest of the hash entries at the top level are the names of the resources you define. Each resource gets a configuration hash of its own for containing resource-specific parameters as well as the actual address data.</p> <h2>RESOURCE CONFIG</h2>
<p>Within a resource, you have two basic options. You can either directly specify a set of &quot;label =&gt; address&quot; pairs which are all the same family (IPv4 or IPv6), or you can use the sub-stanzas &quot;addrs_v4&quot; and/or &quot;addrs_v6&quot; to specify one or both families in the same resource.</p>
<p>The &quot;up_thresh&quot;, &quot;service_types&quot;, and &quot;ignore_health&quot; parameters are inherited through every level, and can be overridden at any level (even per-address-family):</p>
<dl> 
<dt><b>up_thresh</b></dt> 
<dd>Floating point, default 0.5, range (0.0 - 1.0]. This configures the per-resource &quot;up_thresh&quot; threshold. More details in &quot;UP THRESH&quot; below.</dd> 
<dt><b>service_types</b></dt> 
<dd>Array of strings, or single string. Default &quot;default&quot;. This sets the monitored service_types for this resource. If an array of more than one is provided, all will be monitored for each address, and the net monitored state will be the minimum (worst) of the set. See <b>gdnsd.config</b>(8) for more details on service_types.</dd> 
<dt><b>ignore_health</b></dt> 
<dd>Boolean, default false. If set to true, the health of individual addresses will not affect whether multifo adds them to the set of output addresses, but it will still be checked and used for the &quot;up_thresh&quot; calculation which is consumed by meta-plugins like geoip and metafo, which might use that information to fail over to a completely different datacenter as a result.</dd>
</dl> <h2>SHORTCUT CONFIG</h2>
<p>If you have no parameters (service_types, up_thresh, ignore_health) to configure in a given stanza (single-family direct resource config, or addrs_v[46]), and do not care about the descriptive per-address labels used in monitoring, you can replace the hash with an array of addresses. The labels will be generated for you as a series of integers starting with 1. For example, the following are equivalent:</p>

<pre>   res1 =&gt; { addrs_v4 =&gt; [ 192.0.2.1, 192.0.2.2 ] }
   res1 =&gt; { addrs_v4 =&gt; { 1 =&gt; 192.0.2.1, 2 =&gt; 192.0.2.2 } }
</pre> <h2>OPERATIONAL MECHANICS</h2>
<p>All of the addresses for all of the resources are monitored using the per-address-family inherited &quot;service_types&quot; specified (default would be the static virtual monitor &quot;up&quot;). When the core daemon requests a lookup for address records of a given family on one of this plugin's resources, it goes through essentially the following process to determine the set of response addresses for that address family: 1) Add all non-DOWN addresses to the result set. 2) If the set of non-DOWN addresses fail the up_thresh check, add *all* addresses to the result set as a fallback. 3) If any address is in the DOWN state, cut the zonefile-specified TTL in half.</p>
<p>If &quot;ignore_health&quot; is true, all addresses are added to the result set regardless of health, but the up_thresh and TTL effects still happen, and the final resource-level state still reflects the overall state as it would without &quot;ignore_health&quot;.</p>
<p>This process is repeated independently for each of the IPv4 and IPv6 address subsets, in the case that a resource has both address families configured (the TTL is only cut in half once of course). Details on the up_thresh check follow:</p> <h2>UP THRESH</h2>
<p>If there are not enough UP addresses to pass the threshold (per address family), all addresses (of a given address family) will be returned as a fallback.</p>
<p>The threshold is implemented mathematically as in the following pseudo-code &quot;if(non_down &gt;= ceil(thresh * total)) threshold_passed;&quot;. For example, if thresh is at the default value of 0.5, and there are 3 total IPv4 addresses, then 2 of them must be non-down to pass the threshold. The net result is that with the default threshold, the plugin will never return an isolated single address from a set of 3. It will either return all 3, or it will return 2/3 if a single address from the set has failed.</p>
<p>When the threshold check fails (and all addresses are returned) for either address family, resource-level total failure will also be signaled to any applicable upstream meta-plugins such as metafo or geoip.</p>
<p>General rules for the results of the up_thresh formula:</p>
<ul> <li>A threshold of 1.0 will only pass if <b>all</b> addresses are not-down. This is mostly pointless, you might as well not monitor anything and set up these addresses as a static set in a zonefile.</li> <li>A threshold of 0.01 will pass even if only one address is alive and return just that one address, even if it's e.g. the only one left out of 40.</li> <li>Because a threshold of 0.0 is illegal, if all addresses are down the threshold will always fail, returning all addresses.</li>
</ul>
<p>Intermediate value examples: (threshold: non-down/total required to pass threshold):</p>
<ul> <li>0.1: 1/1 1/2 1/3 1/4 1/5 1/6 1/7 1/8 2/16</li> <li>0.2: 1/1 1/2 1/3 1/4 1/5 2/6 2/7 2/8 4/16</li> <li>0.3: 1/1 1/2 1/3 2/4 2/5 2/6 3/7 3/8 5/16</li> <li>0.4: 1/1 1/2 2/3 2/4 2/5 3/6 3/7 4/8 7/16</li> <li>0.5: 1/1 1/2 2/3 2/4 3/5 3/6 4/7 4/8 8/16</li> <li>0.6: 1/1 2/2 2/3 3/4 3/5 4/6 5/7 5/8 10/16</li> <li>0.7: 1/1 2/2 3/3 3/4 4/5 5/6 5/7 6/8 12/16</li> <li>0.8: 1/1 2/2 3/3 4/4 4/5 5/6 6/7 7/8 13/16</li> <li>0.9: 1/1 2/2 3/3 4/4 5/5 6/6 7/7 8/8 15/16</li>
</ul> <h2>SEE ALSO</h2>
<p><b>gdnsd.config</b>(5), <b>gdnsd.zonefile</b>(5), <b>gdnsd</b>(8), <b>gdnsd-plugin-simplefo</b>(8)</p>
<p>The gdnsd manual.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2012 Brandon L Black &lt;blblack@gmail.com&gt;</p>
<p>This file is part of gdnsd.</p>
<p>gdnsd is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>gdnsd is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with gdnsd. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
