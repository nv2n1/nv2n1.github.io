---
title: "Zonemaster::Engine::Nameserver(3)"
name: "zonemaster-engine-nameserver"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zonemaster-engine-nameserver/"
description: "Zonemaster::Engine::Nameserver – object representing a DNS nameserver"
---

<p>Zonemaster::Engine::Nameserver – object representing a DNS nameserver</p> <h2>SYNOPSIS</h2>
<pre><code>    my $ns = Zonemaster::Engine::Nameserver-&gt;new({ name =&gt; 'ns.nic.se', address =&gt; '212.247.7.228' });
    my $p = $ns-&gt;query('www.iis.se', 'AAAA');</code></pre><h2>DESCRIPTION</h2>
<p>This is a very central object in the Zonemaster::Engine framework. All DNS communications with the outside world pass through here, so we can do things like synthesizing and recording traffic. All the objects are also unique per name/IP pair, and creating a new one with an already existing pair will return the existing object instead of creating a new one. Queries and their responses are cached by IP address, so that a specific query will only be sent once to each address (even if there are multiple objects for that address with different names).</p>
<p>Class methods on this class allows saving and loading cache contents.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>name</dt> 
<dd>A Zonemaster::Engine::DNSName object holding the nameserver's name.</dd> 
<dt>address</dt> 
<dd>A Net::IP::XS object holding the nameserver's address.</dd> 
<dt>dns</dt> 
<dd>The Zonemaster::LDNS object used to actually send and receive DNS queries.</dd> 
<dt>cache</dt> 
<dd>A reference to a Zonemaster::Engine::Nameserver::Cache object holding the cache of sent queries. Not meant for external use.</dd> 
<dt>times</dt> 
<dd>A reference to a list with elapsed time values for the queries made through this nameserver.</dd> 
<dt>blacklisted</dt> 
<dd>A reference to a hash used to prevent sending subsequent queries to the name server after specific queries have failed. <p>The mechanism will only trigger on no response from non-EDNS SOA queries and is protocol dependent (i.e. TCP/UDP). It can be disabled on a per query basis with blacklisting_disabled, or globally with &quot;$BLACKLISTING_ENABLED&quot; in Zonemaster::Engine::Constants.</p> </dd>
</dl> <h2>CLASS METHODS</h2>
<dl> 
<dt>new</dt> 
<dd>Construct a new object.</dd> 
<dt>save($filename)</dt> 
<dd>Save the entire object cache to the given filename, using the byte-order-independent Storable format.</dd> 
<dt>restore($filename)</dt> 
<dd>Replace the entire object cache with the contents of the named file.</dd> 
<dt><b>all_known_nameservers()</b></dt> 
<dd>Class method that returns a list of all nameserver objects in the global cache.</dd> 
<dt><b>empty_cache()</b></dt> 
<dd>Remove all cached nameserver objects and queries.</dd>
</dl> <h2>INSTANCE METHODS</h2>
<dl> 
<dt>query($name, $type, $flagref)</dt> 
<dd>Send a DNS query to the nameserver the object represents. $name and $type are the name and type that will be queried for ($type defaults to 'A' if it's left undefined). $flagref is a reference to a hash, the keys of which are flags and the values are their corresponding values. The available flags are as follows. All but 'class' and 'edns_details' directly correspond to methods in the Zonemaster::LDNS object.</dd>
</dl> <dl> 
<dt>class</dt> 
<dd>Defaults to 'IN' if not set.</dd> 
<dt>usevc</dt> 
<dd>Send the query via TCP (only).</dd> 
<dt>retrans</dt> 
<dd>The retransmission interval.</dd> 
<dt>dnssec</dt> 
<dd>Set the DO flag in the query. Defaults to false. <p>If set to true, it becomes an EDNS query. Value overridden by &quot;edns_details{do}&quot; (if also given). More details in edns_details below.</p> </dd> 
<dt>debug</dt> 
<dd>Set the debug flag in the resolver, producing output on STDERR as the query process proceeds.</dd> 
<dt>recurse</dt> 
<dd>Set the RD flag in the query.</dd> 
<dt>timeout</dt> 
<dd>Set the timeout for the outgoing sockets. May or may not be observed by the underlying network stack.</dd> 
<dt>retry</dt> 
<dd>Set the number of times the query is tried.</dd> 
<dt>igntc</dt> 
<dd>If set to true, incoming response packets with the TC flag set are not automatically retried over TCP.</dd> 
<dt>fallback</dt> 
<dd>If set to true, incoming response packets with the TC flag set fall back to EDNS and/or TCP.</dd> 
<dt>blacklisting_disabled</dt> 
<dd>If set to true, prevents a name server from being blacklisted.</dd> 
<dt>edns_size</dt> 
<dd>Set the EDNS0 UDP maximum size. The value must be comprised between 0 and 65535. Defaults to 0, or 512 if the query is a non-DNSSEC EDNS query, or 1232 if the query is a DNSSEC query. <p>Setting a value other than 0 will also implicitly enable EDNS for the query. Value overridden by &quot;edns_details-&gt;{size}&quot; (if also given). More details in edns_details below.</p> </dd> 
<dt>edns_details</dt> 
<dd>A hash. An empty hash or a hash with any keys below will enable EDNS for the query. <p>The currently supported keys are 'version', 'z', 'do', 'rcode', 'size' and 'data'. See Zonemaster::LDNS::Packet for more details (key names prefixed with 'edns_').</p> <p>Note that flag edns_size also exists (see above) and has the same effect as &quot;edns_details-&gt;{size}&quot;, although the value of the latter will take precedence if both are given.</p> <p>Similarly, note that flag dnssec also exists (see above) and has the same effect as &quot;edns_details-&gt;{do}&quot;, although the value of the latter will take precedence if both are given.</p> </dd>
</dl> 
<dl> 
<dt><b>string()</b></dt> 
<dd>Returns a string representation of the object. Normally this is just the name and IP address separated by a slash.</dd> 
<dt>compare($other)</dt> 
<dd>Used for overloading comparison operators.</dd> 
<dt><b>sum_time()</b></dt> 
<dd>Returns the total time spent sending queries and waiting for responses.</dd> 
<dt><b>min_time()</b></dt> 
<dd>Returns the shortest time spent on a query.</dd> 
<dt><b>max_time()</b></dt> 
<dd>Returns the longest time spent on a query.</dd> 
<dt><b>average_time()</b></dt> 
<dd>Returns the average time spent on queries.</dd> 
<dt><b>median_time()</b></dt> 
<dd>Returns the median query time.</dd> 
<dt><b>stddev_time()</b></dt> 
<dd>Returns the standard deviation for the whole set of query times.</dd> 
<dt>add_fake_delegation($domain,$data)</dt> 
<dd>Adds fake delegation information to this specific nameserver object. Takes the same arguments as the similarly named method in Zonemaster::Engine. This is primarily used for internal information, and using it directly will likely give confusing results (but may be useful to model certain kinds of misconfigurations).</dd> 
<dt>add_fake_ds($domain, $data)</dt> 
<dd>Adds fake DS information to this nameserver object. Takes the same arguments as the similarly named method in Zonemaster::Engine.</dd> 
<dt>axfr( $domain, $callback, $class )</dt> 
<dd>Does an AXFR for the requested domain from the nameserver. The callback function will be called once for each received RR, with that RR as its only argument. To continue getting more RRs, the callback must return a true value. If it returns a true value, the AXFR will be aborted. See Zonemaster::LDNS::axfr for more details.</dd> 
<dt><b>source_address()</b></dt> 
<dd> <pre>    my $src_address = source_address();
    </pre> <p>Returns the configured IPv4 or IPv6 source address to be used by the underlying DNS resolver for sending queries, or &quot;undef&quot; if the source address is the empty string.</p> </dd> 
<dt><b>empty_cache()</b></dt> 
<dd>Clears the caches of Zonemaster::Engine::Nameserver (name server names and IP addresses) and Zonemaster::Engine::Nameserver::Cache (query and response packets) objects.</dd>
</dl>
