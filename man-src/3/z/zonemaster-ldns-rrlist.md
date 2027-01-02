---
title: "Zonemaster::LDNS::RRList(3)"
name: "zonemaster-ldns-rrlist"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zonemaster-ldns-rrlist/"
description: "Zonemaster::LDNS::RRList – class representing lists of resource records."
---

<p>Zonemaster::LDNS::RRList – class representing lists of resource records.</p> <h2>SYNOPSIS</h2>
<pre><code>    my $rrlist = Zonemaster::LDNS::RRList-&gt;new( $rrs_aref );</code></pre><h2>CLASS METHODS</h2>
<dl> 
<dt><b>new()</b></dt> 
<dd>Creates a new empty Zonemaster::LDNS::RRList object.</dd> 
<dt>new($rrs)</dt> 
<dd>Creates a new Zonemaster::LDNS::RRList object for the given resource records. <p>Takes a reference to an array of Zonemaster::LDNS::RR objects.</p> <p>Returns a Zonemaster::LDNS::RRList object.</p> </dd>
</dl> <h2>INSTANCE METHODS</h2>
<dl> 
<dt><b>count()</b></dt> 
<dd>Returns the number of RRs in the list.</dd> 
<dt>compare($other)</dt> 
<dd>Compares two Zonemaster::LDNS::RRList. The order of Zonemaster::LDNS::RR objects in the list does not matter. The TTL field is ignored, and the comparison of domain names is case insensitive. <p>Returns an integer, where 0 indicates equality.</p> </dd> 
<dt>get($pos)</dt> 
<dd> <pre>    my $rr = Zonemaster::LDNS::RRList-&gt;get( 0 );
    </pre> <p>Retrieves the RR in the given position from the list.</p> <p>Takes an integer.</p> <p>Returns a Zonemaster::LDNS::RR object, or &quot;undef&quot; if there was no RR.</p> </dd> 
<dt>push($rr)</dt> 
<dd>Pushes an RR onto the list.</dd> 
<dt><b>pop()</b></dt> 
<dd>Pops an RR off the list.</dd> 
<dt><b>is_rrset()</b></dt> 
<dd>Returns true or false depending on if the list is an RRset or not. <p>Note that the underlying LDNS function appears to have a bug as the comparison of the owner name field is case sensitive. See https://github.com/NLnetLabs/ldns/pull/251.</p> </dd> 
<dt><b>string()</b></dt> 
<dd>Returns a string with the list of RRs in presentation format.</dd> 
<dt>do_compare($other)</dt> 
<dd>Calls the XS &quot;compare&quot; method with the arguments it needs, rather than the ones overloading gives.</dd> 
<dt>to_string</dt> 
<dd>Calls the XS &quot;string&quot; method with the arguments it needs, rather than the ones overloading gives. Functionally identical to <b>string()</b> from the Perl level, except for being a tiny little bit slower.</dd>
</dl>
