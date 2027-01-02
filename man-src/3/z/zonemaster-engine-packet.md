---
title: "Zonemaster::Engine::Packet(3)"
name: "zonemaster-engine-packet"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zonemaster-engine-packet/"
description: "Zonemaster::Engine::Packet – wrapping object for Zonemaster::LDNS::Packet objects"
---

<p>Zonemaster::Engine::Packet – wrapping object for Zonemaster::LDNS::Packet objects</p> <h2>SYNOPSIS</h2>
<pre><code>    my $packet = $ns-&gt;query('iis.se', 'NS');
    my @rrs = $packet-&gt;get_records('ns');</code></pre><h2>ATTRIBUTES</h2>
<dl> 
<dt>packet</dt> 
<dd>Holds the Zonemaster::LDNS::Packet the object is wrapping.</dd>
</dl> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>new</dt> 
<dd>Construct a new instance.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>no_such_record</dt> 
<dd>Returns true if the packet represents an existing DNS node lacking any records of the requested type.</dd> 
<dt>no_such_name</dt> 
<dd>Returns true if the packet represents a nonexistent DNS node.</dd> 
<dt>is_redirect</dt> 
<dd>Returns true if the packet is a redirect to another set of nameservers.</dd> 
<dt>get_records($type[, @section])</dt> 
<dd>Returns the Zonemaster::LDNS::RR objects of the requested type in the packet. If the optional @section argument is given, and is a list of &quot;answer&quot;, &quot;authority&quot; and &quot;additional&quot;, only RRs from those sections are returned.</dd> 
<dt>get_records_for_name($type, $name[, @section])</dt> 
<dd>Returns all Zonemaster::LDNS::RR objects for the given name in the packet. If the optional @section argument is given, and is a list of &quot;answer&quot;, &quot;authority&quot; and &quot;additional&quot;, only RRs from those sections are returned.</dd> 
<dt>has_rrs_of_type_for_name($type, $name[, @section])</dt> 
<dd>Returns true if the packet holds any RRs of the specified type for the given name. If the optional @section argument is given, and is a list of &quot;answer&quot;, &quot;authority&quot; and &quot;additional&quot;, only RRs from those sections are returned.</dd> 
<dt>answerfrom</dt> 
<dd>Wrapper for the underlying packet method, that replaces undefined values with the string &quot;&lt;unknown&gt;&quot;.</dd> 
<dt>TO_JSON</dt> 
<dd>Support method for JSON to be able to serialize these objects.</dd>
</dl> <h2>METHODS PASSED THROUGH</h2>
<p>These methods are passed through transparently to the underlying Zonemaster::LDNS::Packet object.</p>
<dl> 
<dt>data</dt> 
 
<dt>rcode</dt> 
 
<dt>aa</dt> 
 
<dt>ra</dt> 
 
<dt>tc</dt> 
 
<dt>question</dt> 
 
<dt>answer</dt> 
 
<dt>authority</dt> 
 
<dt>additional</dt> 
 
<dt>string</dt> 
 
<dt>unique_push</dt> 
 
<dt>timestamp</dt> 
 
<dt>type</dt> 
 
<dt>edns_size</dt> 
 
<dt>edns_rcode</dt> 
 
<dt>edns_version</dt> 
 
<dt>edns_z</dt> 
 
<dt>edns_data</dt> 
 
<dt>has_edns</dt> 
 
<dt>id</dt> 
 
<dt>querytime</dt> 
 
<dt>do</dt> 
 
<dt>opcode</dt> 

</dl>
