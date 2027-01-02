---
title: "Net::LDNS::RR(3)"
name: "net-ldns-rr"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ldns-rr/"
description: "Net::LDNS::RR – common baseclass for all classes representing resource records."
---

<p>Net::LDNS::RR – common baseclass for all classes representing resource records.</p> <h2>SYNOPSIS</h2>
<pre><code>    my $rr = Net::LDNS::RR-&gt;new('www.iis.se IN A 91.226.36.46');</code></pre><h2>OVERLOADS</h2>
<p>This class overloads stringify and comparisons ('&quot;&quot;', '&lt;=&gt;' and 'cmp').</p> <h2>CLASS METHOD</h2>
<dl> 
<dt>new($string)</dt> 
<dd>Creates a new RR object of a suitable subclass, given a string representing an RR in common presentation format.</dd>
</dl> <h2>INSTANCE METHODS</h2>
<dl> 
<dt><b>owner()</b></dt> 
 
<dt><b>name()</b></dt> 
<dd>These two both return the owner name of the RR.</dd> 
<dt><b>ttl()</b></dt> 
<dd>Returns the ttl of the RR.</dd> 
<dt><b>type()</b></dt> 
<dd>Return the type of the RR.</dd> 
<dt><b>class()</b></dt> 
<dd>Returns the class of the RR.</dd> 
<dt><b>string()</b></dt> 
<dd>Returns a string with the RR in presentation format.</dd> 
<dt>do_compare($other)</dt> 
<dd>Calls the XS &quot;compare&quot; method with the arguments it needs, rather than the ones overloading gives.</dd> 
<dt>to_string</dt> 
<dd>Calls the XS &quot;string&quot; method with the arguments it needs, rather than the ones overloading gives. Functionally identical to <b>string()</b> from the Perl level, except for being a tiny little bit slower.</dd> 
<dt><b>rd_count()</b></dt> 
<dd>The number of RDATA objects in this RR.</dd> 
<dt>rdf($postion)</dt> 
<dd>The raw data of the RDATA object in the given position. The first item is in position 0. If an attempt is made to fetch RDATA from a position that doesn't have any, an exception will be thrown.</dd>
</dl>
