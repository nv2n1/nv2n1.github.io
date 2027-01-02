---
title: "Net::LDNS::Packet(3)"
name: "net-ldns-packet"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ldns-packet/"
description: "Net::LDNS::Packet – objects representing DNS packets"
---

<p>Net::LDNS::Packet – objects representing DNS packets</p> <h2>SYNOPSIS</h2>
<pre><code>    my $p = $resolver-&gt;query('www.iis.se');
    foreach my $rr ($p-&gt;answer) {
        say $rr-&gt;string if $rr-&gt;type eq 'A';
    }</code></pre><h2>CLASS METHODS</h2>
<dl> 
<dt>new($name, $type, $class)</dt> 
<dd>Create a new packet, holding nothing by a query record for the provided triplet. $type and $class are optional, and default to A and IN respectively.</dd> 
<dt>new_from_wireformat($data)</dt> 
<dd>Creates a new Net::LDNS::Packet object from the given wireformat data, if possible. Throws an exception if not.</dd>
</dl> <h2>INSTANCE METHODS</h2>
<dl> 
<dt>rcode([$string])</dt> 
<dd>Returns the packet RCODE. If given an argument, tries to set the RCODE to the relevant value. If the given string isn't recognized as an RCODE, an exception will be thrown.</dd> 
<dt>opcode([$string])</dt> 
<dd>Returns the packet OPCODE. If given an argument, tries to set the OPCODE to the relevant value. If the given string isn't recognized as an OPCODE, an exception will be thrown.</dd> 
<dt>id([$value])</dt> 
<dd>Returns the packet id number. If given an argument, sets the ID value to that value.</dd> 
<dt><b>qr()</b></dt> 
 
<dt><b>aa()</b></dt> 
 
<dt><b>tc()</b></dt> 
 
<dt><b>rd()</b></dt> 
 
<dt><b>cd()</b></dt> 
 
<dt><b>ra()</b></dt> 
 
<dt><b>ad()</b></dt> 
 
<dt><b>do()</b></dt> 
<dd>Reads and/or sets the equivalently named flags.</dd> 
<dt><b>size()</b></dt> 
<dd>Returns the length of the packet's wireformat form in octets.</dd> 
<dt><b>edns_size()</b></dt> 
<dd>Gets and/or sets the EDNS0 UDP size.</dd> 
<dt><b>edns_rcode()</b></dt> 
<dd>Gets and/or sets the EDNS0 Extended RCODE field.</dd> 
<dt><b>needs_edns()</b></dt> 
<dd>This method returns true if the packet has the DO flag set, an EDNS0 size set, and EDNS0 extended RCODE set or if the OPT pseudo-RR has one or more RDATA fields. It can fail to correctly flag a packet with an OPT pseudo-RR as having EDNS, if the pseudo-RR specifies an UDP size of zero, an extended RCODE of zero and the DO flag is unset. Since any UDP size less than 512 must be interpreted as 512, packets like that should be very rare in practice if they exist at all. <p>Note that the OPT pseudo-RR is not visible as an RR in the packet, nor is it included in the RR count header fields.</p> </dd> 
<dt><b>has_edns()</b></dt> 
<dd>An alias for <b>needs_edns()</b>.</dd> 
<dt>edns_version($version)</dt> 
<dd>Get or set the EDNS version in the packet. For incoming packets, returns 0 if the packet does not have an OPT pseudo-RR and 0 if it's an EDNS0 packet. It's thus rather pointless until such time as EDNS1 is defined.</dd> 
<dt>querytime([$value])</dt> 
<dd>Returns the time the query this packet is the answer to took to execute, in milliseconds. If given a value, sets the querytime to that value.</dd> 
<dt>answerfrom($ipaddr)</dt> 
<dd>Returns and optionally sets the IP address the packet was received from. If an attempt is made to set it to a string that cannot be parsed as an IPv4 or IPv6 address, an exception is thrown.</dd> 
<dt>timestamp($time)</dt> 
<dd>The time when the query was sent or received (the ldns docs don't specify), as a floating-point value on the Unix time_t scale (that is, the same kind of value used by <b>Time::HiRes::time()</b>). Conversion effects between floating-point and &quot;struct timeval&quot; means that the precision of the value is probably not reliable at the microsecond level, even if you computer's clock happen to be.</dd> 
<dt><b>question()</b></dt> 
 
<dt><b>answer()</b></dt> 
 
<dt><b>authority()</b></dt> 
 
<dt><b>additional()</b></dt> 
<dd>Returns list of objects representing the RRs in the named section. They will be of classes appropriate to their types, but all will have &quot;Net::LDNS::RR&quot; as a base class.</dd> 
<dt>unique_push($section, $rr)</dt> 
<dd>Push an RR object into the given section, if an identical RR isn't already present. If the section isn't one of &quot;question&quot;, &quot;answer&quot;, &quot;authority&quot; or &quot;additional&quot; an exception will be thrown. $rr must be a Net::LDNS::RR subclass.</dd> 
<dt><b>string()</b></dt> 
<dd>Returns a string with the packet and its contents in common presentation format.</dd> 
<dt><b>wireformat()</b></dt> 
<dd>Returns a Perl string holding the packet in wire format.</dd> 
<dt><b>type()</b></dt> 
<dd>Returns the ldns library's guess as to the content of the packet. One of the strings &quot;question&quot;, &quot;referral&quot;, &quot;answer&quot;, &quot;nxdomain&quot;, &quot;nodata&quot; or &quot;unknown&quot;.</dd>
</dl>
