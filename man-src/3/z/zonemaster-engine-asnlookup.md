---
title: "Zonemaster::Engine::ASNLookup(3)"
name: "zonemaster-engine-asnlookup"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zonemaster-engine-asnlookup/"
description: "Zonemaster::Engine::ASNLookup – do lookups of ASNs for IP addresses"
---

<p>Zonemaster::Engine::ASNLookup – do lookups of ASNs for IP addresses</p> <h2>SYNOPSIS</h2>
<pre><code>   my ( $asnref, $prefix, $raw, $ret_code ) = Zonemaster::Engine::ASNLookup-&gt;get_with_prefix( '8.8.4.4' );
   my $asnref = Zonemaster::Engine::ASNLookup-&gt;get( '192.168.0.1' );</code></pre><h2>FUNCTION</h2>
<dl> 
<dt>get($addr)</dt> 
<dd>As <b>get_with_prefix()</b>, except it returns only the list of AS numbers for the address, if any.</dd> 
<dt>get_with_prefix($addr)</dt> 
<dd>Takes a string (or a Net::IP::XS object) with a single IP address, and does a lookup in either: a) Cymru-style DNS zone or b) RIPE whois server, depending on Zonemaster::Engine::Profile setting &quot;asn_db{style}&quot;. <p>Returns a list of a reference to a list of AS numbers, a Net::IP::XS object of the covering prefix for that AS, a string of the raw query, and a string of the return code for that query.</p> </dd>
</dl>
