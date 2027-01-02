---
title: "Zonemaster::Engine::Util(3)"
name: "zonemaster-engine-util"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zonemaster-engine-util/"
description: "Zonemaster::Engine::Util – utility functions for other Zonemaster modules"
---

<p>Zonemaster::Engine::Util – utility functions for other Zonemaster modules</p> <h2>SYNOPSIS</h2>
<pre><code>    use Zonemaster::Engine::Util;
    info(TAG =&gt; { some =&gt; 'argument'});
    my $ns = ns($name, $address);
    my $name = name('whatever.example.org');</code></pre><h2>EXPORTED FUNCTIONS</h2>
<dl> 
<dt>info($tag, $href)</dt> 
<dd>Creates and returns a Zonemaster::Engine::Logger::Entry object. The object is also added to the global logger object's list of entries.</dd> 
<dt>ns($name, $address)</dt> 
<dd>Creates and returns a nameserver object with the given name and address.</dd> 
<dt>name($string_name_or_zone)</dt> 
<dd>Creates and returns a Zonemaster::Engine::DNSName object for the given argument.</dd> 
<dt>zone($name)</dt> 
<dd>Returns a Zonemaster::Engine::Zone object for the given name.</dd> 
<dt>parse_hints($string)</dt> 
<dd>Parses a string in the root hints format into the format expected by Zonemaster::Engine::Resolver-&gt;<b>add_fake_addresses()</b>. <p>Returns a hashref with domain names as keys and arrayrefs to IP addresses as values.</p> <p>Throws an exception if the inputs is not valid root hints text.</p> <p>A root hints file is a valid RFC 1035 zone file of the same type IANA publishes to be used as hint file for name servers &lt;https://www.internic.net/domain/named.root&gt;.</p> <p>In addition to being valid zone file the following restrictions are imposed on the root hints format:</p> </dd>
</dl> <ul> <li>The file must not contain any $TTL, $ORIGIN, $INCLUDE or $GENERATE directives.</li> <li>The class field of all records must be &quot;IN&quot; or absent. If class is absent, IN is assumed.</li> <li>The TTL field may be absent or present. The TTL value is ignored.</li> <li>The RR type of all DNS records must be NS, A or AAAA.</li> <li>The file must contain at least one NS record.</li> <li>The owner name of all NS records must be &quot;.&quot;.</li> <li>For every NS record there must be at least one address record (A or AAAA) whose owner name is identical to the domain name in the RDATA of the NS record.</li> <li>All address records (A or AAAA) must have an owner name that is identical to the domain name in the RDATA of some NS record in the zone.</li>
</ul> 
<dl> 
<dt>serial_gt($serial_a, $serial_b) Checks if serial_a is greater than serial_b, according to serial number arithmetic as defined in RFC1982, section 3.2.</dt> 
<dd>Return a boolean.</dd> 
<dt>scramble_case</dt> 
<dd>This routine provides a special effect: sCraMBliNg tHe CaSe</dd> 
<dt>should_run_test</dt> 
<dd>Check if a test is blacklisted and should run or not.</dd> 
<dt>ipversion_ok</dt> 
<dd>Check if IP version operations are permitted. Tests are done against Zonemaster::Engine::Profile-&gt;effective content.</dd> 
<dt>test_levels</dt> 
<dd>WIP, here to please Pod::Coverage.</dd>
</dl>
