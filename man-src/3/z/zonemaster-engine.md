---
title: "Zonemaster::Engine(3)"
name: "zonemaster-engine"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zonemaster-engine/"
description: "Zonemaster::Engine – A tool to check the quality of a DNS zone"
---

<p>Zonemaster::Engine – A tool to check the quality of a DNS zone</p> <h2>SYNOPSIS</h2>
<pre><code>    my @results = Zonemaster::Engine-&gt;test_zone('iis.se')</code></pre><h2>INTRODUCTION</h2>
<p>This manual describes the main Zonemaster::Engine module. If what you're after is documentation on the Zonemaster test engine as a whole, see Zonemaster::Engine::Overview.</p> <h2>METHODS</h2>
<dl> 
<dt><b>init_engine()</b></dt> 
<dd>Run the initialization tasks if they have not been run already. This method is called automatically in INIT block.</dd> 
<dt>test_zone($name)</dt> 
<dd>Runs all available tests and returns a list of Zonemaster::Engine::Logger::Entry objects.</dd> 
<dt>test_module($module, $name)</dt> 
<dd>Runs all available tests for the zone with the given name in the specified module.</dd> 
<dt>test_method($module, $method, $name)</dt> 
<dd>Run one particular test method in one particular module for one particular zone. The requested module must be in the list of currently enabled modules (that is, not a module disabled by the current profile), and the method must be listed in the metadata of the module exports. If those requirements are fulfilled, the method will be called with the provided arguments.</dd> 
<dt>zone($name)</dt> 
<dd>Returns a Zonemaster::Engine::Zone object for the given name.</dd> 
<dt>ns($name, $address)</dt> 
<dd>Returns a Zonemaster::Engine::Nameserver object for the given name and address.</dd> 
<dt><b>profile()</b></dt> 
<dd>Returns the effective profile (Zonemaster::Engine::Profile object).</dd> 
<dt><b>logger()</b></dt> 
<dd>Returns the global Zonemaster::Engine::Logger object.</dd> 
<dt><b>all_tags()</b></dt> 
<dd>Returns a list of all the tags that can be logged for all available test modules.</dd> 
<dt><b>all_methods()</b></dt> 
<dd>Returns a hash, where the keys are test module names and the values are lists with the names of the test methods in that module.</dd> 
<dt>recurse($name, $type, $class)</dt> 
<dd>Does a recursive lookup for the given name, type and class, and returns the resulting packet (if any). Simply calls &quot;recurse&quot; in Zonemaster::Engine::Recursor on a globally stored object.</dd> 
<dt><b>can_continue()</b></dt> 
<dd>In case of critical condition that prevents tool to process tests, add test here and return False.</dd> 
<dt>save_cache($filename)</dt> 
<dd>After running the tests, save the accumulated cache to a file with the given name.</dd> 
<dt>preload_cache($filename)</dt> 
<dd>Before running the tests, load the cache with information from a file with the given name. This file must have the same format as is produced by &quot;<b>save_cache()</b>&quot;.</dd> 
<dt>asn_lookup($ip)</dt> 
<dd>Takes a single IP address (string or Net::IP::XS object) and returns a list of AS numbers, if any.</dd> 
<dt><b>modules()</b></dt> 
<dd>Returns a list of the loaded test modules. Exactly the same as &quot;modules&quot; in Zonemaster::Engine::Test.</dd> 
<dt>add_fake_delegation($domain, $data, %flags)</dt> 
<dd>This method adds some fake delegation information to the system. <p>The arguments are a domain name, and a hashref with delegation information. The keys in the hash are nameserver names, and the values are arrayrefs of IP addresses for their corresponding nameserver. Alternatively the IP addresses may be specified as an `undef` which is handled the same as an empty arrayref.</p> <p>For each provided nameserver with an empty list of addresses, either a &quot;FAKE_DELEGATION_NO_IP&quot; or a &quot;FAKE_DELEGATION_IN_ZONE_NO_IP&quot; message is emitted.</p> <p>The only recognized flag is &quot;fill_in_empty_oob_glue&quot;. This flag is boolean and defaults to true. If this flag is true, this method updates the given $data by looking up and filling in some glue addresses. Specifically the glue addresses for any nameserver name that are out-of-bailiwick of the given $domain and that comes with an empty list of addresses.</p> <p>Returns `1` if all name servers in $data have non-empty lists of glue (after they've been filled in) or if `fill_in_empty_oob_glue` is false. Otherwise it returns `undef`.</p> <p>Examples:</p>  <pre>    Zonemaster::Engine-&gt;add_fake_delegation(
        'lysator.liu.se' =&gt; {
            'ns1.nic.fr' =&gt; [ ],
            'ns.nic.se'  =&gt; [ '212.247.7.228',  '2a00:801:f0:53::53' ],
            'i.ns.se'    =&gt; [ '194.146.106.22', '2001:67c:1010:5::53' ],
            'ns3.nic.se' =&gt; [ '212.247.8.152',  '2a00:801:f0:211::152' ]
        },
    );
    </pre> <p>returns 1.</p>  <pre>    Zonemaster::Engine-&gt;add_fake_delegation(
        'lysator.liu.se' =&gt; {
            'ns1.lysator.liu.se' =&gt; [ ],
            'ns.nic.se'  =&gt; [ '212.247.7.228',  '2a00:801:f0:53::53' ],
            'i.ns.se'    =&gt; [ '194.146.106.22', '2001:67c:1010:5::53' ],
            'ns3.nic.se' =&gt; [ '212.247.8.152',  '2a00:801:f0:211::152' ]
        }
    );
    </pre> <p>returns &quot;undef&quot; (signalling that fake delegation with empty glue was added to the system).</p>  <pre>    Zonemaster::Engine-&gt;add_fake_delegation(
        'lysator.liu.se' =&gt; {
            'ns1.nic.fr' =&gt; [ ],
            'ns.nic.se'  =&gt; [ '212.247.7.228',  '2a00:801:f0:53::53' ],
            'i.ns.se'    =&gt; [ '194.146.106.22', '2001:67c:1010:5::53' ],
            'ns3.nic.se' =&gt; [ '212.247.8.152',  '2a00:801:f0:211::152' ]
        },
        fill_in_empty_oob_glue =&gt; 0,
    );
    </pre> <p>returns 1. It does not even attempt to fill in glue for ns1.nic.fr.</p> </dd> 
<dt>add_fake_ds($domain, $data)</dt> 
<dd>This method adds fake DS records to the system. The arguments are a domain name, and a reference to a list of references to hashes. The hashes in turn must have the keys &quot;keytag&quot;, &quot;algorithm&quot;, &quot;type&quot; and &quot;digest&quot;, with the values holding the corresponding data. The digest data should be a single unbroken string of hexadecimal digits. <p>Example:</p>  <pre>   Zonemaster::Engine-&gt;add_fake_ds(
      'nic.se' =&gt; [
         { keytag =&gt; 16696, algorithm =&gt; 5, type =&gt; 2, digest =&gt; '40079DDF8D09E7F10BB248A69B6630478A28EF969DDE399F95BC3B39F8CBACD7' },
         { keytag =&gt; 16696, algorithm =&gt; 5, type =&gt; 1, digest =&gt; 'EF5D421412A5EAF1230071AFFD4F585E3B2B1A60' },
      ]
   );
    </pre> </dd> 
<dt><b>start_time_now()</b></dt> 
<dd>Set the logger's start time to the current time.</dd> 
<dt><b>reset()</b></dt> 
<dd>Reset logger start time to current time, empty the list of log messages, clear nameserver object cache, clear recursor cache and clear all cached results of MethodsV2.</dd>
</dl> <h2>AUTHORS</h2>
<p>Vincent Levigneron &lt;vincent.levigneron at nic.fr&gt; - Current maintainer</p>
<p>Calle Dybedahl &lt;calle at init.se&gt; - Original author</p> <h2>LICENSE</h2>
<p>This is free software under a 2-clause BSD license. The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
