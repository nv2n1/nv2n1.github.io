---
title: "Zonemaster::LDNS::RR(3)"
name: "zonemaster-ldns-rr"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zonemaster-ldns-rr/"
description: "Zonemaster::LDNS::RR – common baseclass for all classes representing resource records."
---

<p>Zonemaster::LDNS::RR – common baseclass for all classes representing resource records.</p> <h2>SYNOPSIS</h2>
<pre><code>    my $rr = Zonemaster::LDNS::RR-&gt;new('www.iis.se IN A 91.226.36.46');</code></pre><h2>OVERLOADS</h2>
<p>This class overloads stringify and comparisons ('&quot;&quot;', '&lt;=&gt;' and 'cmp').</p> <h2>CLASS METHOD</h2>
<dl> 
<dt>new($string)</dt> 
<dd>Creates a new RR object, which is an instance of a suitable subclass of Zonemaster::LDNS::RR, given a string representing an RR in common presentation format. <p>If a subclass of Zonemaster::LDNS::RR exists that is suitable for the resource record’s type (e.g. Zonemaster::LDNS::RR::AAAA, Zonemaster::LDNS::RR::TXT, etc.), then the resulting object is an instance of that subclass.</p> <p>If no such subclass exists (e.g. when passed a resource record of an unknown type or a type not yet supported by Zonemaster-LDNS), the resulting object is an instance of Zonemaster::LDNS::RR. The instance methods defined in this class will still work, but there is no support for structured access to the resource record’s RDATA.</p> </dd>
</dl> <h2>INSTANCE METHODS</h2>
<dl> 
<dt><b>owner()</b></dt> 
<dd>Returns the owner name of the RR.</dd> 
<dt><b>name()</b></dt> 
<dd>An alias of <b>owner()</b>.</dd> 
<dt><b>ttl()</b></dt> 
<dd>Returns the ttl of the RR.</dd> 
<dt><b>type()</b></dt> 
<dd>Return the type of the RR.</dd> 
<dt><b>class()</b></dt> 
<dd>Returns the class of the RR.</dd> 
<dt><b>string()</b></dt> 
<dd>Returns a string with the RR in presentation format.</dd> 
<dt>compare($other)</dt> 
<dd>Compares two Zonemaster::LDNS::RR. The TTL field is ignored, and the comparison of domain names is case insensitive. <p>Returns an integer, where 0 indicates equality.</p> </dd> 
<dt>do_compare($other)</dt> 
<dd>Calls the XS &quot;compare&quot; method with the arguments it needs, rather than the ones overloading gives.</dd> 
<dt>to_string</dt> 
<dd>Calls the XS &quot;string&quot; method with the arguments it needs, rather than the ones overloading gives. Functionally identical to <b>string()</b> from the Perl level, except for being a tiny little bit slower.</dd> 
<dt><b>rd_count()</b></dt> 
<dd>The number of RDATA objects in this RR.</dd> 
<dt>rdf($postion)</dt> 
<dd>The raw data of the RDATA object in the given position. The first item is in position 0. If an attempt is made to fetch RDATA from a position that doesn't have any, an exception will be thrown.</dd>
</dl>
