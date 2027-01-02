---
title: "gdnsd-plugin-geoip(8)"
name: "gdnsd-plugin-geoip"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gdnsd-plugin-geoip/"
description: "gdnsd-plugin-geoip – gdnsd meta-plugin for GSLB + failover via MaxMind's GeoIP2 databases"
---

<p>gdnsd-plugin-geoip – gdnsd meta-plugin for GSLB + failover via MaxMind's GeoIP2 databases</p> <h2>SYNOPSIS</h2>
<p>Minimal example gdnsd config file using this plugin:</p><pre><code>  plugins =&gt; { geoip =&gt; {
    maps =&gt; {
      my_prod_map =&gt; {
        geoip2_db =&gt; GeoIP2-City.mmdb,
        datacenters =&gt; [dc-03, dc-02, dc-01, dc-fail],
        map =&gt; {
            EU =&gt; {
                DE =&gt; [dc-03, dc-01, dc-fail],
                CH =&gt; [dc-01, dc-03, dc-fail]
            },
            NA =&gt; { MX =&gt; [dc-02, dc-fail] }
        }
      },
      my_auto_map =&gt; {
        geoip2_db =&gt; GeoIP2-Country.mmdb,
        datacenters =&gt; [dc1, dc2],
        auto_dc_coords =&gt; {
           dc1 =&gt; [ 38.9, -77 ],
           dc2 =&gt; [ 50.1, 8.7 ],
        }
      }
    },
    resources =&gt; {
      prod_www =&gt; {
        map =&gt; my_prod_map
        service_types =&gt; up
        dcmap =&gt; {
          dc-01 =&gt; 192.0.2.1,
          dc-02 =&gt; { lb01 =&gt; 192.0.2.2, lb02 =&gt; 192.0.2.3 },
          dc-03 =&gt; [ 192.0.2.4, 192.0.2.5, 192.0.2.6 ],
          dc-fail =&gt; last.resort.cname.example.net.
        }
      }
      corp_www =&gt; {
        map =&gt; my_auto_map
        dcmap =&gt; {
          dc1 =&gt; 192.0.2.100,
          dc2 =&gt; 192.0.2.101
        }
      }
    }
  }}</code></pre><p>Example zonefile RRs in zone example.com:</p><pre><code>  www      600 DYNA geoip!prod_www
  www-dc01 600 DYNA geoip!prod_www/dc-01
  www.corp 600 DYNA geoip!corp_www</code></pre><h2>DESCRIPTION</h2>
<p><b>gdnsd-plugin-geoip</b> uses MaxMind's GeoIP2 binary databases to map address and CNAME results based on geography and monitored service availability. It fully supports both IPv6 and the emerging edns-client-subnet standard. If a request contains the edns-client-subnet option with a source netmask greater than zero, the edns-client-subnet information will be used instead of the source IP of the request (the IP of the querying cache).</p>
<p>It supports the GeoIP2 format databases, which typically end in <i>.mmdb</i>. It does not supports the legacy GeoIP1 format databases (which typically end in <i>.dat</i>).</p>
<p>It can also be used with no GeoIP database at all, in which case the only network-mapping input comes from the &quot;nets&quot; config data or an external &quot;nets&quot; file, which explicitly map subnets to datacenter lists.</p>
<p>This plugin can operate in an automatic distance-based mode (using a City-level database's coordinate information) It can also operate coordinate-free and rely on the user to configure a hierarchical map of cascading default user-location-to-datacenter mappings, starting at the continent level.</p>
<p>The two modes can also be effectively mixed at geographic boundaries.</p>
<p>For each &quot;map&quot; you define (which maps geographic location codes to preference-ordered lists of your datacenter locations), this plugin merges all of the raw GeoIP subnets into the largest possible supernets which contain identical responses in your configuration. These in turn are used to set larger edns-client-subnet scope masks than you'd see simply returning raw GeoIP results.</p> <h2>PLUGIN_METAFO</h2>
<p>The documentation for <b>gdnsd-plugin-metafo</b>(8) is required reading for understanding the geoip plugin documentation here. The geoip plugin is an exact superset of the metafo plugin, and re-uses almost all of the metafo plugin's source code. Metafo does failover along a single, global, ordered list of datacenters. What plugin_geoip adds on top of the functionality of metafo is the ability to have the order of the datacenter failover list become dynamic per-request based on geographic hints derived from the client's network address.</p> <h2>FILE LOCATIONS</h2>
<p>The configuration of this plugin can reference several external configuration and/or data files. By default, all files referenced in this plugin's configuration are loaded from the <i>geoip</i> subdirectory of the daemon's configuration directory (default <i>/etc/gdnsd</i>). You can load from other locations by specifying absolute file paths.</p> <h2>CONFIGURATION - TOP-LEVEL</h2>
<p>The top level of the geoip plugin's configuration (i.e. &quot;plugins =&gt; { geoip =&gt; { ... } }&quot;) supports only three explicit keys. One is the optional setting &quot;undefined_datacenters_ok&quot;.</p>
<p>The other two are required and expanded upon in detail in the next two sections: &quot;maps&quot;, and &quot;resources&quot;. The &quot;maps&quot; section defines one or more named mappings of location information from GeoIP binary databases to ordered subsets of datacenter names. The &quot;resources&quot; section defines one or more named resources, each of which references one of the named maps and resolves datacenter names to specific sets of addresses or CNAMEs.</p>
<p>Any other keys present at this level will be inherited down inside of each per-resource hash inside the &quot;resources&quot; stanza, acting as per-resource defaults for anything not defined explicitly there.</p> <h3>&quot;undefined_datacenters_ok = false&quot;</h3>
<p>Boolean, default false. If set to true, geoip resources are allowed to leave some of the datacenters specified in their &quot;map&quot; undefined in their resource-level &quot;dcmap&quot;. For example, a map M might define 3 datacenters named A, B, and C, but a resource using map M might only define result addresses for datacenters B and C in its &quot;dcmap&quot;. This would otherwise be a hard configuration error.</p>
<p><b>!!! DANGER !!!</b> - Setting this value to true is a good way to shoot yourself in the foot if you're not very careful about how your maps and resources are configured with respect to each other, especially in &quot;City Auto Mode&quot;. Maps are calculated without any knowledge of the resources that use them. If a specific network or location maps to a list of datacenters which contains none of the defined datacenters for a given resource, the results of runtime queries for that resource from that location or network will be the empty set (no answer records at all). This is virtually guaranteed to happen in &quot;City Auto Mode&quot; if the number of undefined datacenters in a resource is greater than or equal to the map's &quot;auto_dc_limit&quot;.</p> <h2>CONFIGURATION - MAPS</h2>
<p>All &quot;maps&quot;-level configuration keys are the names of the maps you choose to define. A map, conceptually, is a mapping between geography and/or network topology to varying ordered datacenter sub-sets. The value of each named map must be a hash, and the following configuration keys apply within:</p> <h3>&quot;geoip2_db = GeoIP2-City.mmdb&quot;</h3>
<p>String, filename, optional. This is the filename of a MaxMind GeoIP2 format database. It should contain either the City or Country data model. There is no distinction made here for the IP version, and it is normal for these databases to contain both IPv4 and IPv6 data together. If one or the other is missing, clients using that address family will be defaulted.</p> <h3>&quot;datacenters = [ one, two, three, ... ]&quot;</h3>
<p>Array of strings, required. This is the total set of datacenter names used by this map. You must define at least one datacenter name (although 2 or more would be infinitely more useful). At this time, there is a maximum limit of 254 datacenter names per map, although this could be raised if anyone requires it. The order specified here is the fallback default result ordering in various default cases (e.g. if no explicit top-level map default list is given).</p> <h3>&quot;ignore_ecs = true&quot;</h3>
<p>Boolean, default false. If this is set to &quot;true&quot;, all resources using this map will ignore EDNS Client Subnet (ECS) information when performing lookups against the map, relying solely on the DNS source IP for the lookup. If the client provided ECS in such a query, the response will also contain the ECS option to signal that we're ECS aware in general, but the response scope mask will be set to zero to signal the cache that the ECS data wasn't used and the result is globally cacheable.</p>
<p>This is useful for situations in which the map is intentionally meant to operate solely on recursor IPs rather than ECS IPs, but other maps serviced by the same authserver do make use of ECS data, and thus the global <b>edns_client_subnet</b> config option can't be used to disable handling the option completely for the whole server.</p> <h3>&quot;nets = { ... }&quot;</h3>
<p>Key-value hash, optional (see below for alternate form). If specified, the contents should be key-value pairs of &quot;network/netmask&quot; mapped to a datacenter name (or an array of datacenter names). Any network-to-datacenter mappings specified here will override mappings determined via GeoIP. Note that it is illegal to specify networks in the IPv4-like subspaces of IPv6 other than v4compat, but it is legal to specify actual IPv4 networks (which are treated identically to v4compat). See the section on IPv4 Compatible Addresses later in this document for more details. The order of the networks is unimportant; they will always be sorted and inserted such that an entry which is a subnet of another entry is not obliterated by the parent supernet.</p>

<pre>    nets =&gt; {
        10.0.0.0/8 =&gt; [ dc1, dc2 ],
        192.0.2.128/25 =&gt; dc3
        2001:DB8::/32 =&gt; [ dc4, dc5, dc6 ],
    }
</pre>
<p>In the case that one entry is a subnet of another with a different result dclist, the entries are merged correctly such that the supernet surrounds the subnet. In the case of an exact duplicate entry (or an effective one, after merging smaller subnets) with a different dclist, it is arbitrary which one &quot;wins&quot; and the condition is warned about. If you care about this case, you should sanitize your nets data beforehand with an external tool and/or parse for the warning message in log outputs.</p> <h3>&quot;nets = nets_file_name&quot;</h3>
<p>String pathname, optional. A variant of the above, but the contents of the key-value hash are loaded from the named external file. This makes life easier for external tools and scripts generating large sets of nets entries (e.g. from BGP data). The file will be monitored for changes and reloaded at runtime much like the GeoIP databases.</p> <h3>&quot;map = { ... }&quot;</h3>
<p>Key-value hash, optional. This is the heart of a named map which uses GeoIP: the map itself, which maps places to ordered lists of datacenters. It requires &quot;geoip2_db&quot; is also specified, and makes no sense without it.</p>
<p>This is a nested key-value hash. At each level, the keys are location codes (continent, country, region/subdivision, or city information depending on depth), and the values are either an ordered datacenter array (e.g. &quot;[ dc03, dc01, dc04 ]&quot;), or a sub-hash containing a deeper level of distinction. At each layer, a special key named &quot;default&quot; is available, which sets the default for everything within the current scope. The top-level default itself defaults to the ordered list from &quot;datacenters&quot; in the normal case. If the entire &quot;map&quot; stanza is missing or empty, you just get the default behavior of &quot;default&quot;. A datacenter array can also be empty, which implies that this location is mapped to receive no response data (the server will still respond to the query, and will not issue an NXDOMAIN. It will simply be a NODATA/NOERROR response like you'd get if there were no records of this type, but could be records of other types for the same name).</p> <h3>GeoIP2 Location Data Hierarchy</h3>
<p>The top level of the map hierarchy is comprised of MaxMind's seven continent codes: &quot;AF&quot; for Africa, &quot;AS&quot; for Asia, &quot;NA&quot; for North America, &quot;SA&quot; for South America, &quot;EU&quot; for Europe, &quot;OC&quot; for Oceania, and &quot;AN&quot; for Antarctica. The next level is the ISO 3166-1 2-letter country code.</p>
<p>From here there are a number of Subdivision levels, the count of which varies for different network database entries. In the US, for example, there is only one level of subdivision data for the US States. In the Czech Republic there are two levels of subdivision: first into 14 regions, and then further into 91 districts. Subdivisions are all specified using their ISO 3166-2 codes directly.</p>
<p>After all subdivision levels, the final level is the City level. The City names are all in the UTF-8 character set. Currently this plugin only uses the English city names from the database, even though other languages may be available depending on the database.</p>
<p>As a pragmatic answer to the issues that can arise with multiple subdivision layers, the map automatically searches deeper in the database data when no map match is found at a given level of the map hierarchy beneath the Country level. This means you can skip over any levels of Subdivision detail in your map that are irrelevant to you.</p>
<p>For example, this targets the New Zealand regional council subdivision of Otago without explicitly specifying the enclosing subdivision for the South Island:</p>

<pre>  { OC =&gt; { NZ =&gt; { OTA =&gt; [...] } } }
</pre>
<p>As another example, this works correctly for targeting the city of Paris without caring about what layers of subdivisions lie between it and FR:</p>

<pre>  { EU =&gt; { FR =&gt; { Paris =&gt; [...] } } }
</pre> <h2>CONFIGURATION - MAPS - CITY AUTO MODE</h2>
<p>&quot;City-auto-mode&quot; is a special mode of operation that automatically maps out the world to your datacenters based on coordinate math, so that you don't have to manually construct a complex hierarchical &quot;map&quot;. It can still be mixed with &quot;map&quot; of course, allowing you to use auto-mode for only select geographic areas if you wish (or disabling it for select areas by specifying manual lists). The key parameter is &quot;auto_dc_coords&quot;, which enables city-auto-mode. This requires a City-level GeoIP2 database; the Country ones don't contain coordinate information.</p>
<dl> 
<dt>&quot;auto_dc_coords = { ... }&quot;</dt> 
<dd>Key-value hash, optional. If this option is specified, the whole map's basic mode of operation changes to &quot;city-auto-mode&quot;. The contents of the hash are a key for each datacenter named in &quot;datacenters&quot;, with their values set to an array of &quot;[lat, lon]&quot; in decimal degree units. When city-auto-mode is enabled by this, the following configuration-validation changes occur from the default, static-mapping mode: the loaded GeoIP2 database(s) are required be City-level databases, and the special keyword &quot;auto&quot; becomes a legal &quot;datacenter list&quot; in the &quot;map&quot; stanza. <p>With city-auto-mode enabled, the top-level map &quot;default&quot; defaults to &quot;auto&quot;, but can be overridden with a manual list. For any location that maps to &quot;auto&quot;, the coordinates specified here in &quot;auto_dc_coords&quot; will be compared with the coordinates from the City-level database(s) to determine an automatic distance-sorted datacenter list.</p> <p>If you omit one or more defined datacenters from the coordinate list in &quot;auto_dc_coords&quot;, those datacenters will not be used in automatic results, but will still be available for manual use via &quot;map&quot; and/or &quot;nets&quot; entries.</p> </dd> 
<dt>&quot;auto_dc_limit = N&quot;</dt> 
<dd>Unsigned integer, optional, default 3. When city-auto-mode is in effect, this is the upper length limit for auto-generated lists. 3 is a reasonable default even if you have a considerably longer set of datacenters, as this provides a primary as well as two fallbacks. Raising this to a large number in the presence of a long datacenter list will cause the set of unique result datacenter lists to increase rapidly, and thus reduce the optimization of the final result database for edns-client-subnet purposes. It's really not worth raising this value in almost any case, unless you really need to handle more than 3 random datacenters going offline at the same time and still have clients fail elsewhere. The value zero is treated as unlimited (highly un-recommended).</dd>
</dl>
<p>Under city-auto-mode, when the top-level default is (explicitly or implicitly) &quot;auto&quot;, there is still a fallback static ordering which is the whole ordered &quot;datacenters&quot; list, which is the normal static default &quot;default&quot; when not in city-auto-mode. This fallback is used when no location information is available at all (e.g. IPv6 client vs IPv4 GeoIP DB, Anonymous Proxies, etc).</p> <h2>MAP TESTING</h2>
<p>A binary program &quot;gdnsd_geoip_test&quot; is included. This can be used directly from the commandline, parses the relevant bits of your gdnsd config file for geoip map info, and then provides datacenter list results for IP address + map combinations supplied by the user. Useful for debugging your maps and testing the mapping of client IPs. It has a separate manpage <b>gdnsd_geoip_test</b>(1).</p> <h2>CONFIGURATION - RESOURCES</h2>
<p>Resource-level configuration within the &quot;resources&quot; stanza is nearly identical to the resources configuration of the metafo plugin, with all of the same basic behaviors about synthesizing or directly referencing the configuration of other plugins per-datacenter.</p>
<p>One difference is that metafo's per-resource &quot;datacenters&quot; array is replaced with &quot;map =&gt; mapname&quot;, which references one of the maps defined in the &quot;maps&quot; stanza, described in detail earlier. The set of defined datacenters in the &quot;dcmap&quot; stanza must match the total set of datacenters defined by the referenced map, unless &quot;undefined_datacenters_ok&quot; is set to &quot;true&quot; (see warnings and documentation above).</p>
<p>The &quot;skip_first&quot; flag can also be set per resource, and is much more useful with the geoip plugin than it is with the basic metafo plugin. If this flag is set, the first datacenter in the failover list for a given lookup will be skipped, allowing the definition of a &quot;second choice&quot; resource using the same basic map definition as the first choice. In this case the original first choice is *never* a possible answer, and the rest of the logic (e.g. skipping datacenters marked as down) proceeds as normal with the remaining list. If the map entry and/or the resource definition have already reduced the effective datacenter count to one, the flag has no effect.</p> <h2>META-PLUGIN INTERACTION</h2>
<p>Both of the meta-plugins (&quot;metafo&quot; and &quot;geoip&quot;) can reference their own as well as each others' resources by direct reference within a &quot;dcmap&quot;, so long as a resource does not directly refer to itself. This allows plugin-layering configurations such as geoip -&gt; metafo -&gt; weighted, or metafo -&gt; geoip -&gt; multifo, or even metafo -&gt; metafo -&gt; simplefo, etc.</p>
<p>Bear in mind that once you begin using inter-meta-plugin references, you could create a reference loop. gdnsd does not currently detect or prevent such loops, and they will cause complete runtime failure when queried, probably by running out of stack space during recursion.</p>
<p>Additionally, &quot;geoip&quot; can synthesize configuration for &quot;metafo&quot; resources, but the reverse does not hold; &quot;metafo&quot; cannot synthesize configuration for &quot;geoip&quot; resources.</p> <h2>IPv4 Compatible Addresses</h2>
<p>This plugin knows of six different relatively-trivial ways to map IPv4 addresses into the IPv6 address space. These are shown below in as much detail matters to this plugin, with &quot;NNNN:NNNN&quot; in place of the copied IPv4 address bytes:</p>

<pre>         ::0000:NNNN:NNNN/96   # RFC 4291 - v4compat (deprecated)
         ::ffff:NNNN:NNNN/96   # RFC 4291 - v4mapped
    ::ffff:0000:NNNN:NNNN/96   # RFC 2765 - SIIT (obsoleted)
       64:ff9b::NNNN:NNNN/96   # RFC 6052 - Well-Known Prefix
    2001:0000:X:NNNN:NNNN/32   # RFC 4380 - Teredo (IPv4 bits are flipped)
           2002:NNNN:NNNN::/16 # RFC 3056 - 6to4
    (in the Teredo case above, &quot;X&quot; represents some variable non-zero bytes
     that occupy the center 64 bits of the address).
</pre>
<p>All of this plugin's internal lookup databases are IPv6 databases, and any IPv4-like information is always stored in the v4compat space within these databases. When doing runtime lookups all other v4-like addresses (raw IPv4 addresses, v4mapped, SIIT, WKP, Teredo, and 6to4) are converted to the canonical v4compat IPv6 representation before querying the internal databases. The other representations (v4mapped, SIIT, WKP, Teredo, 6to4) are Undefined internally, and will never be referenced at lookup-time due to the v4compat conversion mentioned earlier.</p>
<p>The &quot;nets&quot; stanza is not allowed to specify entries in the five undefined v4-like IPv6 spaces (those other than v4compat). Specify those networks as normal IPv4 networks or v4compat networks instead. Legitimate IPv6 &quot;nets&quot; entries which happen to be a supernet of any v4-like spaces will *not* unduly affect v4-like lookups. There is no functional difference between v4compat and native v4 forms in &quot;nets&quot;, e.g. &quot;192.0.2.0/24&quot; and &quot;::C000:0200/120&quot; are completely identical.</p>
<p>GeoIP databases that are natively IPv4-only get all of their data loaded into the v4compat space only. For normal IPv6 GeoIP databases, by default we load the v4compat space directly (which is where MaxMind stores IPv4 data in their IPv6 databases), but ignore the v4mapped/SIIT/Teredo/6to4 spaces (some of which are empty in MaxMind's databases, and some of which simply alias the v4compat space).</p> <h2>ANOTHER CONFIG EXAMPLE</h2>
<p>A relatively-maximal example config, showing the interaction of valid &quot;maps&quot; and &quot;resources&quot; sections:</p>

<pre>  service_types =&gt; {
    xmpp_svc =&gt; { plugin =&gt; &quot;tcp_connect&quot;, ... }
    www_svc =&gt; { plugin =&gt; &quot;http_status&quot;, ... }
  }
  plugins =&gt; {
    geoip =&gt; {
      maps =&gt; {
        my_prod_map =&gt; {
          geoip2_db =&gt; GeoIP2-City.mmdb,
          datacenters =&gt; [us-01, de-01, sg-01],
          map =&gt; {
              # Hierarchy is Continent -&gt; Country -&gt; Region -&gt; City
              NA =&gt; {
                US =&gt; {
                  Dallas =&gt; [sg-01],
                }
              }
              SA =&gt; [us-01, sg-01, de-01],
              EU =&gt; {
                default =&gt; [de-01, us-01, sg-01],
                CH =&gt; {
                  Geneve =&gt; {
                    Geneva =&gt; [sg-01],
                  }
                }
              }
              AF =&gt; [de-01, us-01, sg-01],
              AS =&gt; [sg-01, de-01, us-01],
              OC =&gt; [sg-01, us-01, de-01],
          }
          nets =&gt; {
              10.0.0.0/8 =&gt; [ de-01 ],
              2001:DB8::/32 =&gt; [ us-01 ],
          }
        }
        my_auto_map =&gt; {
          geoip2_db =&gt; GeoIP2-City.mmdb,
          datacenters =&gt; [us-01, de-01, sg-01],
          auto_dc_coords =&gt; {
             us-01 =&gt; [ 38.9, -77 ],
             de-01 =&gt; [ 50.1, 8.7 ],
             sg-01 =&gt; [ 1.3, 103.9 ],
          }
        }
      }
      resources =&gt; {
        prod_app =&gt; {
          map =&gt; my_auto_map
          # these two are inherited multifo config keys
          #  for all of the dcmap below:
          service_types =&gt; [www_svc, xmpp_svc],
          up_thresh =&gt; 0.4,
          dcmap =&gt; {
            us-01 =&gt; {
              lb01 =&gt; 192.0.2.1,
              lb02 =&gt; 192.0.2.2,
              lb03 =&gt; 192.0.2.3,
              lb01.v6 =&gt; 2001:DB8::1,
              lb02.v6 =&gt; 2001:DB8::2,
              lb03.v6 =&gt; 2001:DB8::3,
            },
            sg-01 =&gt; {
              lb01 =&gt; 192.0.2.4,
              lb02 =&gt; 192.0.2.5,
              lb03 =&gt; 192.0.2.6,
              lb01.v6 =&gt; 2001:DB8::4,
              lb02.v6 =&gt; 2001:DB8::5,
              lb03.v6 =&gt; 2001:DB8::6,
            },
            de-01 =&gt; {
              lb01 =&gt; 192.0.2.7,
              lb02 =&gt; 192.0.2.8,
              lb03 =&gt; 192.0.2.9,
              lb01.v6 =&gt; 2001:DB8::7,
              lb02.v6 =&gt; 2001:DB8::8,
              lb03.v6 =&gt; 2001:DB8::9,
            },
          }
        },
        prod_cdn =&gt; {
          map =&gt; my_prod_map,
          dcmap =&gt; {
            us-01 =&gt; us-cdn-provider.example.net.
            sg-01 =&gt; asia-cdn-provider.example.net.
            de-01 =&gt; europe-cdn-provider.example.net.
          }
        }
      }
    }
  }
</pre>
<p>Example zonefile RRs in zone example.com:</p>

<pre>  app     600 DYNA geoip!prod_app
  app.us  600 DYNA geoip!prod_app/us-01
  app.sg  600 DYNA geoip!prod_app/sg-01
  app.de  600 DYNA geoip!prod_app/de-01
  content 600 DYNC geoip!prod_cdn
</pre> <h2>EXAMPLE OF METAFO-&gt;GEOIP CITY-AUTO-MODE w/ LAST RESORT CNAME</h2>
<pre>  plugins =&gt; {
    geoip =&gt; {
      maps =&gt; {
        auto_map =&gt; {
          geoip2_db =&gt; GeoIP2-City.mmdb,
          datacenters =&gt; [dc1, dc2, dc3, dc4],
          auto_dc_coords =&gt; {
             dc1 =&gt; [ 38.9, -77 ],
             dc2 =&gt; [ 50.1, 8.7 ],
             dc3 =&gt; [ 20.2, 88.9 ],
             dc4 =&gt; [ 39.0, -20 ],
          },
          # only fail through the nearest 2 before giving up:
          auto_dc_limit =&gt; 2,
        }
      },
      resources =&gt; {
        www_real =&gt; {
          map =&gt; my_auto_map,
          service_types =&gt; [ http, xmpp ],
          dcmap =&gt; {
            dc1 =&gt; 192.0.2.100,
            dc2 =&gt; 192.0.2.101,
            dc3 =&gt; 192.0.2.102,
            dc4 =&gt; 192.0.2.103
          }
        }
      }
    },
    metafo =&gt; {
      resources =&gt; {
        www =&gt; {
          datacenters =&gt; [ real, backup ],
          dcmap =&gt; {
            real =&gt; %geoip!www_real,
            backup =&gt; backup-host.example.net.
          }
        }
      }
    }
  }
  And in the example.com zonefile:
  ; This tries through the closest 2/4 datacenters to
  ;   the client from the geoip map, and if both of
  ;   those are down it returns a CNAME to backup-host.example.net.
  ;   for a downtime message or something:
  www DYNC metafo!www
</pre> <h2>SEE ALSO</h2>
<p><b>gdnsd-plugin-metafo</b>(8), <b>gdnsd_geoip_test</b>(1), <b>gdnsd.config</b>(5), <b>gdnsd.zonefile</b>(5), <b>gdnsd</b>(8)</p>
<p>The gdnsd manual.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2012 Brandon L Black &lt;blblack@gmail.com&gt;</p>
<p>This file is part of gdnsd.</p>
<p>gdnsd is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>gdnsd is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with gdnsd. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
