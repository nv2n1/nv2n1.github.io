---
title: "Net::DNS(3)"
name: "net-dns"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns/"
description: "Net::DNS – Perl Interface to the Domain Name System"
---

<p>Net::DNS – Perl Interface to the Domain Name System</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS;
        my $resolver = Net::DNS::Resolver-&gt;new(...);
        my $response = $resolver-&gt;send(...);</code></pre><h2>DESCRIPTION</h2>
<p>Net::DNS is a collection of Perl modules that act as a Domain Name System (DNS) resolver. It allows the programmer to perform DNS queries that are beyond the capabilities of &quot;gethostbyname&quot; and &quot;gethostbyaddr&quot;.</p>
<p>The programmer should be familiar with the structure of a DNS packet and the zone file presentation format described in RFC1035.</p> <h3>Resolver Objects</h3>
<p>A resolver object is an instance of the Net::DNS::Resolver class. A program may have multiple resolver objects, each maintaining its own state information such as the nameservers to be queried, whether recursion is desired, etc.</p> <h3>Packet Objects</h3>
<p>Net::DNS::Resolver queries return Net::DNS::Packet objects. A packet object has five sections:</p>
<ul> <li>header, represented by a Net::DNS::Header object</li> <li>question, a list of no more than one Net::DNS::Question object</li> <li>answer, a list of Net::DNS::RR objects</li> <li>authority, a list of Net::DNS::RR objects</li> <li>additional, a list of Net::DNS::RR objects</li>
</ul> <h3>Update Objects</h3>
<p>Net::DNS::Update is a subclass of Net::DNS::Packet useful for creating dynamic update requests.</p> <h3>Header Object</h3>
<p>The Net::DNS::Header object mediates access to the header data which resides within the corresponding Net::DNS::Packet.</p> <h3>Question Object</h3>
<p>The Net::DNS::Question object represents the content of the question section of the DNS packet.</p> <h3>RR Objects</h3>
<p>Net::DNS::RR is the base class for DNS resource record (RR) objects in the answer, authority, and additional sections of a DNS packet.</p>
<p>Do not assume that RR objects will be of the type requested. The type of an RR object must be checked before calling any methods.</p> <h2>METHODS</h2>
<p>Net::DNS exports methods and auxiliary functions to support DNS updates, zone serial number management, and simple DNS queries.</p> <h3>version</h3>
<pre>        use Net::DNS;
        print Net::DNS-&gt;version, &quot;\n&quot;;
</pre>
<p>Returns the version of Net::DNS.</p> <h3>rr</h3>
<pre>        # Use a default resolver -- can not get an error string this way.
        use Net::DNS;
        my @rr = rr(&quot;example.com&quot;);
        my @rr = rr(&quot;example.com&quot;, &quot;AAAA&quot;);
        my @rr = rr(&quot;example.com&quot;, &quot;AAAA&quot;, &quot;IN&quot;);
        # Use your own resolver object.
        my $res = Net::DNS::Resolver-&gt;new;
        my @rr  = rr($res, &quot;example.com&quot; ... );
        my ($ptr) = rr(&quot;2001:DB8::dead:beef&quot;);
</pre>
<p>The rr() method provides simple RR lookup for scenarios where the full flexibility of Net::DNS is not required.</p>
<p>Returns a list of Net::DNS::RR objects for the specified name or an empty list if the query failed or no record was found.</p>
<p>See &quot;EXAMPLES&quot; for more complete examples.</p> <h3>mx</h3>
<pre>        # Use a default resolver -- can not get an error string this way.
        use Net::DNS;
        my @mx = mx(&quot;example.com&quot;);
        # Use your own resolver object.
        my $res = Net::DNS::Resolver-&gt;new;
        my @mx  = mx($res, &quot;example.com&quot;);
</pre>
<p>Returns a list of Net::DNS::RR::MX objects representing the MX records for the specified name. The list will be sorted by preference. Returns an empty list if the query failed or no MX record was found.</p>
<p>This method does not look up address records; it resolves MX only.</p> <h2>Dynamic DNS Update Support</h2>
<p>The Net::DNS module provides auxiliary functions which support dynamic DNS update requests.</p>

<pre>        $update = Net::DNS::Update-&gt;new( 'example.com' );
        $update-&gt;push( prereq =&gt; nxrrset('example.com. AAAA') );
        $update-&gt;push( update =&gt; rr_add('example.com. 86400 AAAA 2001:DB8::F00') );
</pre> <h3>yxrrset</h3>
<p>Use this method to add an &quot;RRset exists&quot; prerequisite to a dynamic update packet.	There are two forms, value-independent and value-dependent:</p>

<pre>        # RRset exists (value-independent)
        $update-&gt;push( pre =&gt; yxrrset(&quot;host.example.com AAAA&quot;) );
</pre>
<p>Meaning: At least one RR with the specified name and type must exist.</p>

<pre>        # RRset exists (value-dependent)
        $update-&gt;push( pre =&gt; yxrrset(&quot;host.example.com AAAA 2001:DB8::1&quot;) );
</pre>
<p>Meaning: At least one RR with the specified name and type must exist and must have matching data.</p>
<p>Returns a Net::DNS::RR object or &quot;undef&quot; if the object could not be created.</p> <h3>nxrrset</h3>
<p>Use this method to add an &quot;RRset does not exist&quot; prerequisite to a dynamic update packet.</p>

<pre>        $update-&gt;push( pre =&gt; nxrrset(&quot;host.example.com AAAA&quot;) );
</pre>
<p>Meaning: No RRs with the specified name and type can exist.</p>
<p>Returns a Net::DNS::RR object or &quot;undef&quot; if the object could not be created.</p> <h3>yxdomain</h3>
<p>Use this method to add a &quot;name is in use&quot; prerequisite to a dynamic update packet.</p>

<pre>        $update-&gt;push( pre =&gt; yxdomain(&quot;host.example.com&quot;) );
</pre>
<p>Meaning: At least one RR with the specified name must exist.</p>
<p>Returns a Net::DNS::RR object or &quot;undef&quot; if the object could not be created.</p> <h3>nxdomain</h3>
<p>Use this method to add a &quot;name is not in use&quot; prerequisite to a dynamic update packet.</p>

<pre>        $update-&gt;push( pre =&gt; nxdomain(&quot;host.example.com&quot;) );
</pre>
<p>Meaning: No RR with the specified name can exist.</p>
<p>Returns a Net::DNS::RR object or &quot;undef&quot; if the object could not be created.</p> <h3>rr_add</h3>
<p>Use this method to add RRs to a zone.</p>

<pre>        $update-&gt;push( update =&gt; rr_add(&quot;host.example.com AAAA 2001:DB8::c001:a1e&quot;) );
</pre>
<p>Meaning: Add this RR to the zone.</p>
<p>RR objects created by this method should be added to the &quot;update&quot; section of a dynamic update packet. The TTL defaults to 86400 seconds (24 hours) if not specified.</p>
<p>Returns a Net::DNS::RR object or &quot;undef&quot; if the object could not be created.</p> <h3>rr_del</h3>
<p>Use this method to delete RRs from a zone. There are three forms: delete all RRsets, delete an RRset, and delete a specific RR.</p>

<pre>        # Delete all RRsets.
        $update-&gt;push( update =&gt; rr_del(&quot;host.example.com&quot;) );
</pre>
<p>Meaning: Delete all RRs having the specified name.</p>

<pre>        # Delete an RRset.
        $update-&gt;push( update =&gt; rr_del(&quot;host.example.com AAAA&quot;) );
</pre>
<p>Meaning: Delete all RRs having the specified name and type.</p>

<pre>        # Delete a specific RR.
        $update-&gt;push( update =&gt; rr_del(&quot;host.example.com AAAA 2001:DB8::dead:beef&quot;) );
</pre>
<p>Meaning: Delete the RR which matches the specified argument.</p>
<p>RR objects created by this method should be added to the &quot;update&quot; section of a dynamic update packet.</p>
<p>Returns a Net::DNS::RR object or &quot;undef&quot; if the object could not be created.</p> <h2>Zone Serial Number Management</h2>
<p>The Net::DNS module provides auxiliary functions which support policy-driven zone serial numbering regimes.</p>

<pre>        $soa-&gt;serial(SEQUENTIAL);
        $soa-&gt;serial(YYYMMDDxx);
</pre> <h3>SEQUENTIAL</h3>
<pre>        $successor = $soa-&gt;serial( SEQUENTIAL );
</pre>
<p>The existing serial number is incremented modulo 2**32.</p> <h3>UNIXTIME</h3>
<pre>        $successor = $soa-&gt;serial( UNIXTIME );
</pre>
<p>The Unix time scale will be used as the basis for zone serial numbering. The serial number will be incremented if the time elapsed since the previous update is less than one second.</p> <h3>YYYYMMDDxx</h3>
<pre>        $successor = $soa-&gt;serial( YYYYMMDDxx );
</pre>
<p>The 32 bit value returned by the auxiliary YYYYMMDDxx() function will be used as the base for the date-coded zone serial number. Serial number increments must be limited to 100 per day for the date information to remain useful.</p> <h2>Sorting of RR arrays</h2>
<p>rrsort() provides functionality to help you sort RR arrays. In most cases this will give you the result that you expect, but you can specify your own sorting method by using the &quot;Net::DNS::RR::FOO-&gt;set_rrsort_func()&quot; class method. See Net::DNS::RR for details.</p> <h3>rrsort</h3>
<pre>        use Net::DNS;
        my @sorted = rrsort( $rrtype, $attribute, @rr_array );
</pre>
<p>rrsort() selects all RRs from the input array that are of the type defined by the first argument. Those RRs are sorted based on the attribute that is specified as second argument.</p>
<p>There are a number of RRs for which the sorting function is defined in the code.</p>
<p>For instance:</p>

<pre>        my @prioritysorted = rrsort( &quot;SRV&quot;, &quot;priority&quot;, @rr_array );
</pre>
<p>returns the SRV records sorted from lowest to highest priority and for equal priorities from highest to lowest weight.</p>
<p>If the function does not exist then a numerical sort on the attribute value is performed.</p>

<pre>        my @portsorted = rrsort( &quot;SRV&quot;, &quot;port&quot;, @rr_array );
</pre>
<p>If the attribute is not defined then either the default_sort() function or &quot;canonical sorting&quot; (as defined by DNSSEC) will be used.</p>
<p>rrsort() returns a sorted array containing only elements of the specified RR type. Any other RR types are silently discarded.</p>
<p>rrsort() returns an empty list when arguments are incorrect.</p> <h2>EXAMPLES</h2>
<p>The following brief examples illustrate some of the features of Net::DNS. The documentation for individual modules and the demo scripts included with the distribution provide more extensive examples.</p>
<p>See Net::DNS::Update for an example of performing dynamic updates.</p> <h3>Look up host addresses.</h3>
<pre>        use Net::DNS;
        my $res   = Net::DNS::Resolver-&gt;new;
        my $reply = $res-&gt;search( &quot;www.example.com&quot;, &quot;AAAA&quot; );
        die &quot;query failed: &quot;, $res-&gt;errorstring unless $reply;
        foreach my $rr ( $reply-&gt;answer ) {
                print $rr-&gt;address, &quot;\n&quot; if $rr-&gt;can(&quot;address&quot;);
        }
</pre> <h3>Find the nameservers for a domain.</h3>
<pre>        use Net::DNS;
        my $res   = Net::DNS::Resolver-&gt;new;
        my $reply = $res-&gt;query( &quot;example.com&quot;, &quot;NS&quot;);
        die &quot;query failed: &quot;, $res-&gt;errorstring unless $reply;
        foreach $rr ( grep {$_-&gt;type eq &quot;NS&quot;} $reply-&gt;answer ) {
                print $rr-&gt;nsdname, &quot;\n&quot;;
        }
</pre> <h3>Find the MX records for a domain.</h3>
<pre>        use Net::DNS;
        my $name = &quot;example.com&quot;;
        my $res  = Net::DNS::Resolver-&gt;new;
        my @mx   = mx( $res, $name );
        foreach $rr (@mx) {
                print $rr-&gt;preference, &quot;\t&quot;, $rr-&gt;exchange, &quot;\n&quot;;
        }
</pre> <h3>Print domain SOA record in zone file format.</h3>
<pre>        use Net::DNS;
        my $res   = Net::DNS::Resolver-&gt;new;
        my $reply = $res-&gt;query( &quot;example.com&quot;, &quot;SOA&quot; );
        die &quot;query failed: &quot;, $res-&gt;errorstring unless $reply;
        foreach my $rr ( $reply-&gt;answer ) {
                $rr-&gt;print;
        }
</pre> <h3>Perform a zone transfer and print all the records.</h3>
<pre>        use Net::DNS;
        my $res  = Net::DNS::Resolver-&gt;new(
                nameservers =&gt; [&quot;a.iana-servers.net&quot;, &quot;b.iana-servers.net&quot;],
                tcp_timeout =&gt; 20
                );
        my @zone = $res-&gt;axfr(&quot;example.com&quot;);
        warn $res-&gt;errorstring if $res-&gt;errorstring;
        foreach $rr (@zone) {
                $rr-&gt;print;
        }
</pre> <h3>Perform a background query and print the reply.</h3>
<pre>        use Net::DNS;
        my $res    = Net::DNS::Resolver-&gt;new;
        $res-&gt;udp_timeout(10);
        $res-&gt;tcp_timeout(20);
        my $socket = $res-&gt;bgsend( &quot;www.example.com&quot;, &quot;AAAA&quot; );
        while ( $res-&gt;bgbusy($socket) ) {
                # do some work here whilst awaiting the response
                # ...and some more here
        }
        my $packet = $res-&gt;bgread($socket);
        die &quot;query failed: &quot;, $res-&gt;errorstring unless $packet;
        $packet-&gt;print;
</pre> <h2>BUGS</h2>
<p>Net::DNS is slow.</p>
<p>For other items to be fixed, or if you discover a bug in this distribution please use the CPAN bug reporting system.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)1997-2000 Michael Fuhr.</p>
<p>Portions Copyright (c)2002,2003 Chris Reinhardt.</p>
<p>Portions Copyright (c)2005 Olaf Kolkman (RIPE NCC)</p>
<p>Portions Copyright (c)2006 Olaf Kolkman (NLnet Labs)</p>
<p>Portions Copyright (c)2014 Dick Franks</p>
<p>All rights reserved.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>AUTHOR INFORMATION</h2>
<p>Net::DNS is maintained at NLnet Labs (www.nlnetlabs.nl) by Willem Toorop and Dick Franks.</p>
<p>Between 2005 and 2012 Net::DNS was maintained by Olaf Kolkman.</p>
<p>Between 2002 and 2004 Net::DNS was maintained by Chris Reinhardt.</p>
<p>Net::DNS was created in 1997 by Michael Fuhr.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS::Resolver Net::DNS::Question Net::DNS::RR Net::DNS::Packet Net::DNS::Update RFC1035 &lt;https://iana.org/go/rfc1035&gt;</p>
