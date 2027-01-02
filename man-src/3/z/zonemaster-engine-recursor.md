---
title: "Zonemaster::Engine::Recursor(3)"
name: "zonemaster-engine-recursor"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zonemaster-engine-recursor/"
description: "Zonemaster::Engine::Recursor – recursive resolver for Zonemaster"
---

<p>Zonemaster::Engine::Recursor – recursive resolver for Zonemaster</p> <h2>SYNOPSIS</h2>
<pre><code>    my $packet = Zonemaster::Engine::Recursor-&gt;recurse( $name, $type, $dns_class );
    my $pname  = Zonemaster::Engine::Recursor-&gt;parent( 'example.org' );</code></pre><h2>CLASS VARIABLES</h2> <h3>%recurse_cache</h3>
<p>Will cache result of previous queries.</p> <h3>%_fake_addresses_cache</h3>
<p>A hash of hashrefs of arrayrefs. The keys of the top level hash are domain names. The keys of the second level hashes are name server names (normalized to lower case). The elements of the third level arrayrefs are IP addresses.</p>
<p>The IP addresses are those of the nameservers which are used in case of fake delegations (pre-publication tests).</p> <h2>CLASS METHODS</h2> <h3><b>init_recursor()</b></h3>
<p>Initialize the recursor by loading the root hints.</p> <h3>recurse($name[, $type, $class, $ns])</h3>
<p>Does a recursive resolution for the given name down from the root servers (or for the given name server(s), if any). Only the first argument is mandatory. The rest are optional and default to, respectively: 'A', 'IN', and &quot;<b>root_servers()</b>&quot;.</p>
<p>Takes a string or a Zonemaster::Engine::DNSName object (name); and optionally a string (query type), a string (query class), and an arrayref of Zonemaster::Engine::Nameserver objects.</p>
<p>Returns a Zonemaster::Engine::Packet object (which can be &quot;undef&quot;).</p> <h3>parent($name)</h3>
<p>Does a recursive resolution from the root down for the given name (using type &quot;SOA&quot; and class &quot;IN&quot;). If the resolution is successful, it returns the domain name of the second-to-last step. If the resolution is unsuccessful, it returns the domain name of the last step.</p> <h3>get_ns_from($packet, $state)</h3>
<p>Internal method. Takes a packet and a recursion state and returns a list of ns objects. Used to follow redirections.</p> <h3>get_addresses_for($name[, $state])</h3>
<p>Takes a name and returns a (possibly empty) list of IP addresses for that name (in the form of Net::IP::XS objects). When used internally by the recursor it's passed a recursion state as its second argument.</p> <h3>add_fake_addresses($domain, $data)</h3>
<p>Class method to create fake addresses for fake delegations for a specified domain from data provided.</p> <h3>has_fake_addresses($domain)</h3>
<p>Check if there is at least one fake nameserver specified for the given domain.</p> <h3>get_fake_addresses($domain, $nsname)</h3>
<p>Returns a list of all cached fake addresses for the given domain and name server name. Returns an empty list if no data is cached for the given arguments.</p> <h3>get_fake_names($domain)</h3>
<p>Returns a list of all cached fake name server names for the given domain. Returns an empty list if no data is cached for the given argument.</p> <h3>remove_fake_addresses($domain)</h3>
<p>Remove fake delegation data for a specified domain.</p> <h3><b>clear_cache()</b></h3>
<p>Class method to empty the cache of responses to recursive queries (but not the ones for fake delegations).</p>
<p>N.B. This method does not affect fake delegation data.</p> <h3><b>root_servers()</b></h3>
<p>Returns a list of ns objects representing the root servers.</p>

<pre>    my @name_servers = Zonemaster::Engine::Recursor-&gt;root_servers();
</pre>
<p>The default list of root servers is read from a file installed in the shared data directory. This list can be replaced like so:</p>

<pre>    Zonemaster::Engine::Recursor-&gt;remove_fake_addresses( '.' );
    Zonemaster::Engine::Recursor-&gt;add_fake_addresses(
        '.',
        {
            'ns1.example' =&gt; ['192.0.2.1'],
            'ns2.example' =&gt; ['192.0.2.2'],
        }
    );
</pre> <h2>INTERNAL METHODS</h2> <h3><b>_recurse()</b></h3>
<pre>    my ( $p, $state_hash ) = _recurse( $name, $type_string, $dns_class_string, $p, $state_hash );
</pre>
<p>Performs a recursive lookup resolution for the given arguments. Used by the recursive lookup method in this module.</p>
<p>Takes a Zonemaster::Engine::DNSName object, a string (query type), a string (DNS class), a Zonemaster::Engine::Packet object, and a reference to a hash. The mandatory keys for that hash are 'ns' (arrayref), 'count' (integer), 'common' (integer), 'seen' (hash), 'glue' (hash) and optional keys are 'in_progress' (hash), 'candidate' (Zonemaster::Engine::Packet object or &quot;undef&quot;), 'trace' (array), 'tseen' (hash), 'tcount' (integer).</p>
<p>Returns a Zonemaster::Engine::Packet (or &quot;undef&quot;) and a hash.</p> <h3><b>_resolve_cname()</b></h3>
<pre>    my ( $p, $state_hash ) = _resolve_cname( $name, $type_string, $dns_class_string, $p, $state_hash );
</pre>
<p>Performs CNAME resolution for the given arguments. Used by the recursive lookup helper method in this module. If CNAMEs are successfully resolved, a packet (which could be &quot;undef&quot;) is returned and one of the following message tags is logged:</p>
<dl> 
<dt>CNAME_FOLLOWED_IN_ZONE</dt> 
 
<dt>CNAME_FOLLOWED_OUT_OF_ZONE</dt> 

</dl>
<p>Note that CNAME records are also validated and, in case of an error, an empty (&quot;undef&quot;) packet is returned and one of the following message tags will be logged:</p>
<dl> 
<dt>CNAME_CHAIN_TOO_LONG</dt> 
 
<dt>CNAME_LOOP_INNER</dt> 
 
<dt>CNAME_LOOP_OUTER</dt> 
 
<dt>CNAME_NO_MATCH</dt> 
 
<dt>CNAME_RECORDS_CHAIN_BROKEN</dt> 
 
<dt>CNAME_RECORDS_MULTIPLE_FOR_NAME</dt> 
 
<dt>CNAME_RECORDS_TOO_MANY</dt> 

</dl>
<p>Takes a Zonemaster::Engine::DNSName object, a string (query type), a string (DNS class), a Zonemaster::Engine::Packet, and a reference to a hash.</p>
<p>Returns a Zonemaster::Engine::Packet (or &quot;undef&quot;) and a reference to a hash.</p>
