---
title: "Net::DNS::Update(3)"
name: "net-dns-update"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-update/"
description: "Net::DNS::Update – DNS dynamic update packet"
---

<p>Net::DNS::Update – DNS dynamic update packet</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS;
        $update = Net::DNS::Update-&gt;new( 'example.com', 'IN' );
        $update-&gt;push( prereq =&gt; nxrrset('host.example.com. AAAA') );
        $update-&gt;push( update =&gt; rr_add('host.example.com. 86400 AAAA 2001::DB8::F00') );</code></pre><h2>DESCRIPTION</h2>
<p>Net::DNS::Update is a subclass of Net::DNS::Packet, to be used for making DNS dynamic updates.</p>
<p>Programmers should refer to RFC2136 for dynamic update semantics.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>        $update = Net::DNS::Update-&gt;new;
        $update = Net::DNS::Update-&gt;new( 'example.com' );
        $update = Net::DNS::Update-&gt;new( 'example.com', 'IN' );
</pre>
<p>Returns a Net::DNS::Update object suitable for performing a DNS dynamic update.	 Specifically, it creates a packet with the header opcode set to UPDATE and the zone record type to SOA (per RFC 2136, Section 2.3).</p>
<p>Programs must use the <b>push()</b> method to add RRs to the prerequisite and update sections before performing the update.</p>
<p>Arguments are the zone name and the class. The zone and class may be undefined or omitted and default to the default domain from the resolver configuration and IN respectively.</p> <h3>push</h3>
<pre>        $ancount = $update-&gt;push( prereq =&gt; $rr );
        $nscount = $update-&gt;push( update =&gt; $rr );
        $arcount = $update-&gt;push( additional =&gt; $rr );
        $nscount = $update-&gt;push( update =&gt; $rr1, $rr2, $rr3 );
        $nscount = $update-&gt;push( update =&gt; @rr );
</pre>
<p>Adds RRs to the specified section of the update packet.</p>
<p>Returns the number of resource records in the specified section.</p>
<p>Section names may be abbreviated to the first three characters.</p> <h3>unique_push</h3>
<pre>        $ancount = $update-&gt;unique_push( prereq =&gt; $rr );
        $nscount = $update-&gt;unique_push( update =&gt; $rr );
        $arcount = $update-&gt;unique_push( additional =&gt; $rr );
        $nscount = $update-&gt;unique_push( update =&gt; $rr1, $rr2, $rr3 );
        $nscount = $update-&gt;unique_push( update =&gt; @rr );
</pre>
<p>Adds RRs to the specified section of the update packet provided that the RRs are not already present in the same section.</p>
<p>Returns the number of resource records in the specified section.</p>
<p>Section names may be abbreviated to the first three characters.</p> <h2>EXAMPLES</h2>
<p>The first example below shows a complete program. Subsequent examples show only the creation of the update packet.</p>
<p>Although the examples are presented using the string form of RRs, the corresponding ( name =&gt; value ) form may also be used.</p> <h3>Add a new host</h3>
<pre>        #!/usr/bin/perl
        use Net::DNS;
        # Create the update packet.
        my $update = Net::DNS::Update-&gt;new('example.com');
        # Prerequisite is that no address records exist for the name.
        $update-&gt;push( pre =&gt; nxrrset('host.example.com. A') );
        $update-&gt;push( pre =&gt; nxrrset('host.example.com. AAAA') );
        # Add two address records for the name.
        $update-&gt;push( update =&gt; rr_add('host.example.com. 86400 A 192.0.2.1') );
        $update-&gt;push( update =&gt; rr_add('host.example.com. 86400 AAAA 2001:DB8::1') );
        # Send the update to the zone's primary nameserver.
        my $resolver = Net::DNS::Resolver-&gt;new();
        $resolver-&gt;nameservers('DNSprimary.example.com');
        my $reply = $resolver-&gt;send($update);
        # Did it work?
        if ($reply) {
                print 'Update RCODE: ', $reply-&gt;header-&gt;rcode, &quot;\n&quot;;
        } else {
                print 'Update failed: ', $resolver-&gt;errorstring, &quot;\n&quot;;
        }
</pre> <h3>Add an MX record for a name that already exists</h3>
<pre>        my $update = Net::DNS::Update-&gt;new('example.com');
        $update-&gt;push( prereq =&gt; yxdomain('example.com') );
        $update-&gt;push( update =&gt; rr_add('example.com MX 10 mailhost.example.com') );
</pre> <h3>Add a TXT record for a name that does not exist</h3>
<pre>        my $update = Net::DNS::Update-&gt;new('example.com');
        $update-&gt;push( prereq =&gt; nxdomain('info.example.com') );
        $update-&gt;push( update =&gt; rr_add('info.example.com TXT &quot;yabba dabba doo&quot;') );
</pre> <h3>Delete all A records for a name</h3>
<pre>        my $update = Net::DNS::Update-&gt;new('example.com');
        $update-&gt;push( prereq =&gt; yxrrset('host.example.com A') );
        $update-&gt;push( update =&gt; rr_del('host.example.com A') );
</pre> <h3>Delete all RRs for a name</h3>
<pre>        my $update = Net::DNS::Update-&gt;new('example.com');
        $update-&gt;push( prereq =&gt; yxdomain('byebye.example.com') );
        $update-&gt;push( update =&gt; rr_del('byebye.example.com') );
</pre> <h3>Perform DNS update signed using a key generated by BIND tsig-keygen</h3>
<pre>        my $update = Net::DNS::Update-&gt;new('example.com');
        $update-&gt;push( update =&gt; rr_add('host.example.com AAAA 2001:DB8::1') );
        $update-&gt;sign_tsig( $key_file );
        my $reply = $resolver-&gt;send( $update );
        $reply-&gt;verify( $update ) || die $reply-&gt;verifyerr;
</pre> <h3>Signing the DNS update using a customised TSIG record</h3>
<pre>        $update-&gt;sign_tsig( $key_file, fudge =&gt; 60 );
</pre> <h3>Another way to sign a DNS update</h3>
<pre>        use Net::DNS::RR::TSIG;
        my $tsig = create Net::DNS::RR::TSIG( $key_file );
        $tsig-&gt;fudge(60);
        my $update = Net::DNS::Update-&gt;new('example.com');
        $update-&gt;push( update     =&gt; rr_add('host.example.com AAAA 2001:DB8::1') );
        $update-&gt;push( additional =&gt; $tsig );
</pre> <h2>COPYRIGHT</h2>
<p>Copyright (c)1997-2000 Michael Fuhr.</p>
<p>Portions Copyright (c)2002,2003 Chris Reinhardt.</p>
<p>Portions Copyright (c)2015 Dick Franks.</p>
<p>All rights reserved.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::DNS::Packet Net::DNS::Header Net::DNS::RR Net::DNS::Resolver RFC2136 &lt;https://iana.org/go/rfc2136&gt; RFC8945 &lt;https://iana.org/go/rfc8945&gt;</p>
