---
title: "gdnsd-plugin-metafo(8)"
name: "gdnsd-plugin-metafo"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gdnsd-plugin-metafo/"
description: "gdnsd-plugin-metafo – gdnsd plugin for address meta-failover"
---

<p>gdnsd-plugin-metafo – gdnsd plugin for address meta-failover</p> <h2>SYNOPSIS</h2>
<p>Minimal example gdnsd config file using this plugin:</p><pre><code>  plugins =&gt; {
    metafo =&gt; {
      resources =&gt; {
        prod_www =&gt; {
          datacenters =&gt; [ dc-01, dc-02, dc-03 ]
          dcmap =&gt; {
            dc-01 =&gt; 192.0.2.1
            dc-02 =&gt; { lb01 =&gt; 192.0.2.2, lb02 =&gt; 192.0.2.3 }
            dc-03 =&gt; [ 192.0.2.4, 192.0.2.5, 192.0.2.6 ]
          }
        },
        prod_foo =&gt; {
          datacenters =&gt; [ dc-01, dc-02, dc-bk ]
          dcmap =&gt; {
            dc-01 =&gt; { lb01 =&gt; 192.0.1.1, lb02 =&gt; 192.0.1.2 }
            dc-02 =&gt; [ 192.0.5.1, 192.0.5.2, 192.0.5.3 ]
            dc-bk =&gt; fallback.static.cname.example.org.
          }
        }
      }
    }
  }</code></pre><p>Example zonefile RRs in zone example.com:</p><pre><code>  www      600 DYNA metafo!prod_www
  www-dc01 600 DYNA metafo!prod_www/dc-01
  foo      700 DYNC metafo!prod_foo</code></pre><h2>DESCRIPTION</h2>
<p><b>gdnsd-plugin-metafo</b> is a meta-plugin. It does static-ordered address failover between multiple &quot;datacenters&quot; (which may or may not correspond with real datacenters, it's just a convenient label). Each datacenter is defined in terms of other plugins such as &quot;multifo&quot;, &quot;weighted&quot;, etc, as described below.</p> <h2>CONFIGURATION - TOP-LEVEL</h2>
<p>The top level of the metafo plugin's configuration (i.e. &quot;plugins =&gt; { metafo =&gt; { ... } }&quot;) supports only one fixed, required key, &quot;resources&quot;, whose value must be a hash. The contents of &quot;resources&quot; is a key per named resource, with the value defining that resource.</p>
<p>Any other keys present at the top level will be inherited down inside of each per-resource hash inside the &quot;resources&quot; stanza, acting as per-resource defaults for anything not defined explicitly there, as explained below.</p> <h2>CONFIGURATION - RESOURCES</h2>
<p>All keys within the resources stanza represent named resources, which can be referenced by &quot;DYNA&quot; RRs in zonefiles (e.g. &quot;www DYNA metafo!resource_name&quot;). Each resource's value must be a key-value hash configuring the resource itself. Lightweight structural example:</p>

<pre>  plugins =&gt; {
    metafo =&gt; {
      resources =&gt; { resA =&gt; { ... }, resB =&gt; { ... } }
    }
  }
</pre>
<p>Within a resource, there are only three specifically meaningful keys:</p>
<dl> 
<dt>&quot;datacenters = [ A, B, C, ... ]&quot;</dt> 
<dd>Array of datacenter names, required. This is the set of datacenter name labels used for this resource, in the order they will be checked for failover.</dd> 
<dt>&quot;dcmap = { ... }&quot;</dt> 
<dd>Hash, required. The &quot;dcmap&quot; is a key-value hash where the keys must be exactly the list of datacenters defined in this resource's &quot;datacenters&quot; list, and the values defined the address configuration of each datacenter. Another minimal structural example down to this level:  <pre>  plugins =&gt; {
    metafo =&gt; {
      resources =&gt; {
        resA =&gt; {
          datacenters =&gt; [ dc01, dc02 ],
          dcmap =&gt; {
            dc01 =&gt; ???
            dc02 =&gt; ???
          }
        }
      }
    }
  }
    </pre> <p>There are several forms the per-datacenter values (&quot;???&quot; above) can take, documented in the next section.</p> </dd> 
<dt>&quot;skip_first = true&quot;</dt> 
<dd>If this boolean configuration flag is set, the resolver code will skip the first datacenter when resolving this resource. This is mostly useful in the context of the geoip plugin, and is discussed in more detail there.</dd>
</dl>
<p>Any keys other than &quot;datacenters&quot; and &quot;dcmap&quot; at the per-resource level serve as inherited defaults for each per-datacenter configuration inside of the &quot;dcmap&quot;.</p> <h2>PER-DATACENTER RESOLUTION</h2>
<p>The value of the datacenters within the &quot;dcmap&quot; section of a resource can take several forms. It is important to understand that for the most part, plugin_metafo does not deal with this level of results itself, but instead delegates the work at this scope to other plugins. These sub-plugins, in turn, also notify metafo of complete failure at their level, which is the information metafo uses to know to fail over to the next datacenter in the list.</p>
<p>The most direct and obvious way to do this is with a direct reference of the form &quot;%plugin!resource&quot;, as shown here:</p>

<pre>  plugins =&gt; {
    metafo =&gt; {
      resources =&gt; {
        resA =&gt; {
          datacenters =&gt; [ dc1, dc2 ],
          dcmap =&gt; {
            dc1 =&gt; %multifo!res_mfo1
            dc2 =&gt; %multifo!res_mfo2
          }
        }
      }
    }
    multifo =&gt; {
      res_mfo1 =&gt; { lb01 =&gt; 192.0.2.1, lb02 =&gt; 192.0.2.3 }
      res_mfo2 =&gt; { lb01 =&gt; 192.0.2.111, lb02 =&gt; 192.0.2.113 }
    }
  }
</pre>
<p>However, to make life simpler in the simple cases, plugin_metafo can synthesize the lower-level plugin's configuration from a hash, like so:</p>

<pre>  plugins =&gt; {
    metafo =&gt; {
      resources =&gt; {
        resA =&gt; {
          datacenters =&gt; [ dc1, dc2 ],
          dcmap =&gt; {
            dc1 =&gt; { plugin =&gt; multifo, lb01 =&gt; 192.0.2.1, lb02 =&gt; 192.0.2.3 }
            dc2 =&gt; { lb01 =&gt; 192.0.2.111, lb02 =&gt; 192.0.2.113 }
            # the above are effectively treated as:
            # dc1 =&gt; %multifo!metafo_resA_dc1
            # dc2 =&gt; %multifo!metafo_resA_dc2
          }
        }
      }
    }
    # below does not exist in your configfile, but is what plugin_metafo
    #   synthesizes to support the above:
    #multifo =&gt; {
    #  metafo_resA_dc1 =&gt; { lb01 =&gt; 192.0.2.1, lb02 =&gt; 192.0.2.3 }
    #  metafo_resA_dc2 =&gt; { lb01 =&gt; 192.0.2.111, lb02 =&gt; 192.0.2.113 }
    #}
  }
</pre>
<p>Within a hash like the above, the special key &quot;plugin&quot; will be stripped out internally and used to name the plugin we synthesize the config for. &quot;plugin&quot; defaults to &quot;multifo&quot; if not specified. Note that &quot;plugin&quot; could also be specified at the resource level (just inside of the &quot;resA&quot; stanza) to change the default for all &quot;dcmap&quot; entries in one resource, and could also be specified at the outer-most scope (just inside the &quot;metafo&quot; stanza) to change the default for all resources.</p>
<p>The defaulted-down &quot;plugin&quot; is also the default for the direct-reference &quot;%plugin!resource&quot; form discussed earlier. With the correct default plugin name, it can be shortened to just &quot;!resource&quot;.</p>
<p>The same sort of key-value inheritance scheme (top-level -&gt; per-resource level -&gt; per-datacenter level) can also be used for any other parameter in synthesized resource configurations specific to the per-datacenter plugin(s) you are using. A common example would be the &quot;service_types&quot; parameter that most plugins which support monitored address results have. Note that these other values (e.g. service_types) would only apply to synthesized resources, <b>not</b> to direct-references like &quot;%multifo!foo&quot;, which must be configured entirely separately within that plugin's config.</p>
<p>There are three other possible shortcut values for datacenters: a single direct address, an array of addresses, or a single CNAME hostname. If a single IP address or an array of IP addresses are specified, plugin_metafo will synthesize a hash from them with the plugin forced to &quot;multifo&quot; (since it cannot know the syntax of hashes for all other plugins, which may differ), and give them address labels 1, 2, etc.</p>
<p>If the value for a datacenter is a single CNAME hostname, no sub-plugin is used, and that CNAME result is returned directly. Note that any resource with such an entry can only be used with &quot;DYNC&quot; RRs, and not &quot;DYNA&quot; RRs (as is the case if any subplugin's configuration is capable of returning CNAME data).</p>
<p>A much more complete example, showing off most of the features above:</p>

<pre>  plugins =&gt; {
    metafo =&gt; {
      plugin =&gt; multifo # change default for all resources
      service_types =&gt; [ bar ] # default service_types for synthesized below
      resources =&gt; {
        resA =&gt; {
          plugin =&gt; multifo # change default for this resource
          service_types =&gt; [foo, bar] # services types for synthesized below:
          datacenters =&gt; [ dc1, dc2, dc3, dc4, dc5, dc6, dc7, dc8 ],
          dcmap =&gt; {
            dc1 =&gt; { plugin =&gt; multifo, lb01 =&gt; 192.0.2.1, lb02 =&gt; 192.0.2.3 }
            dc2 =&gt; { lb01 =&gt; 192.0.2.111, lb02 =&gt; 192.0.2.113 }
            dc3 =&gt; %simplefo!foo
            dc4 =&gt; { plugin =&gt; simplefo, primary =&gt; 192.0.2.100, secondary =&gt; 192.0.2.101 }
            dc5 =&gt; !bar
            dc6 =&gt; 192.0.2.150
            dc7 =&gt; [ 192.0.2.180, 192.0.2.181 ]
            dc8 =&gt; last.resort.example.com.
          }
        }
      }
    }
    # below, commented-out sections show configuration synthesized
    #   by plugin_metafo, whereas the rest are direct-references that
    #   had to be manually specified here:
    multifo =&gt; {
      # metafo_resA_dc1 =&gt; { lb01 =&gt; 192.0.2.1, lb02 =&gt; 192.0.2.3, service_types =&gt; [foo, bar] }
      # metafo_resA_dc2 =&gt; { lb01 =&gt; 192.0.2.111, lb02 =&gt; 192.0.2.113, service_types =&gt; [foo, bar] }
      bar =&gt; { asd =&gt; 192.0.2.77, xyz =&gt; 192.0.2.88 }
      # metafo_resA_dc6 =&gt; { 1 =&gt; 192.0.2.150, service_types =&gt; [foo, bar] }
      # metafo_resA_dc7 =&gt; { 1 =&gt; 192.0.2.180, 2 =&gt; 192.0.2.181, service_types =&gt; [foo, bar] }
    }
    simplefo =&gt; {
      foo =&gt; { primary =&gt; 192.0.2.80, secondary =&gt; 192.0.2.81 }
      # metafo_resA_dc4 =&gt; { primary =&gt; 192.0.2.100, secondary =&gt; 192.0.2.101, service_types =&gt; [foo, bar] }
    }
  }
</pre>
<p>Note in the example above that &quot;%multifo!bar&quot; and &quot;%simplefo!foo&quot; would have had their default &quot;service_types = up&quot; rather than the one specified at the metafo level, because they were not synthesized. It would be up to you to keep all of the service_types in sync when using direct references.</p> <h2>SYNTHETIC PER-DATACENTER RESOURCES</h2>
<p>This plugin will synthesize additional, per-datacenter resource names from your configuration. They are named as &quot;resname/dcname&quot;. For example, if you define a metafo resource named &quot;prodwww&quot; with the datacenter list &quot;[ pri, sec ]&quot;, the resource names &quot;prodwww/pri&quot; and &quot;prodwww/sec&quot; will be sythesized and can be used in zonefile records, e.g.:</p>

<pre>  www-backup 300 DYNA metafo!prodwww/sec
</pre>
<p>When used, these per-datacenter synthetic resource names cause a given lookup to skip the normal failover process and directly return results from that particular datacenter.</p> <h2>SEE ALSO</h2>
<p><b>gdnsd.config</b>(5), <b>gdnsd.zonefile</b>(5), <b>gdnsd</b>(8)</p>
<p>The gdnsd manual.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2012 Brandon L Black &lt;blblack@gmail.com&gt;</p>
<p>This file is part of gdnsd.</p>
<p>gdnsd is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>gdnsd is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with gdnsd. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
