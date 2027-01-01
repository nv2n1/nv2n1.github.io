---
title: "Net::DNS::Packet(3)"
name: "net-dns-packet"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-packet/"
description: "Net::DNS::Packet – DNS protocol packet"
---

<p>Net::DNS::Packet – DNS protocol packet</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS::Packet;
        $query = Net::DNS::Packet-&gt;new( 'example.com', 'MX', 'IN' );
        $reply = $resolver-&gt;send( $query );</code></pre><h2>DESCRIPTION</h2>
<p>A Net::DNS::Packet object represents a DNS protocol packet.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>        $packet = Net::DNS::Packet-&gt;new( 'example.com' );
        $packet = Net::DNS::Packet-&gt;new( 'example.com', 'MX', 'IN' );
        $packet = Net::DNS::Packet-&gt;new();
</pre>
<p>If passed a domain, type, and class, <b>new()</b> creates a Net::DNS::Packet object which is suitable for making a DNS query for the specified information. The type and class may be omitted; they default to A and IN.</p>
<p>If called with an empty argument list, <b>new()</b> creates an empty packet.</p> <h3>decode</h3>
<pre>        $packet = Net::DNS::Packet-&gt;decode( \$data );
        $packet = Net::DNS::Packet-&gt;decode( \$data, 1 );        # debug
        $packet = Net::DNS::Packet-&gt;new( \$data ... );
</pre>
<p>A new packet object is created by decoding the DNS packet data contained in the scalar referenced by the first argument. The optional second boolean argument enables debugging output.</p>
<p>Returns undef if unable to create a packet object.</p>
<p>Decoding errors, including data corruption and truncation, are collected in the $@ ($EVAL_ERROR) variable.</p>

<pre>        ( $packet, $length ) = Net::DNS::Packet-&gt;decode( \$data );
</pre>
<p>If called in array context, returns a packet object and the number of octets successfully decoded.</p>
<p>Note that the number of RRs in each section of the packet may differ from the corresponding header value if the data has been truncated or corrupted during transmission.</p> <h3>encode</h3>
<pre>        $data = $packet-&gt;encode;
        $data = $packet-&gt;encode( $size );
</pre>
<p>Returns the packet data in binary format, suitable for sending as a query or update request to a nameserver.</p>
<p>Truncation may be specified using a non-zero optional size argument.</p> <h3>header</h3>
<pre>        $header = $packet-&gt;header;
</pre>
<p>Constructor method which returns a Net::DNS::Header object which represents the header section of the packet.</p> <h3>edns</h3>
<pre>        $version = $packet-&gt;edns-&gt;version;
        $UDPsize = $packet-&gt;edns-&gt;size;
</pre>
<p>Auxiliary function which provides access to the EDNS protocol extension OPT RR.</p> <h3>reply</h3>
<pre>        $reply = $query-&gt;reply( $UDPmax );
</pre>
<p>Constructor method which returns a new reply packet.</p>
<p>The optional UDPsize argument is the maximum UDP packet size which can be reassembled by the local network stack, and is advertised in response to an EDNS query.</p> <h3>question, zone</h3>
<pre>        @question = $packet-&gt;question;
</pre>
<p>Returns a list of Net::DNS::Question objects representing the question section of the packet.</p>
<p>In dynamic update packets, this section is known as <b>zone()</b> and specifies the DNS zone to be updated.</p> <h3>answer, pre, prerequisite</h3>
<pre>        @answer = $packet-&gt;answer;
</pre>
<p>Returns a list of Net::DNS::RR objects representing the answer section of the packet.</p>
<p>In dynamic update packets, this section is known as <b>pre()</b> or <b>prerequisite()</b> and specifies the RRs or RRsets which must or must not preexist.</p> <h3>authority, update</h3>
<pre>        @authority = $packet-&gt;authority;
</pre>
<p>Returns a list of Net::DNS::RR objects representing the authority section of the packet.</p>
<p>In dynamic update packets, this section is known as <b>update()</b> and specifies the RRs or RRsets to be added or deleted.</p> <h3>additional</h3>
<pre>        @additional = $packet-&gt;additional;
</pre>
<p>Returns a list of Net::DNS::RR objects representing the additional section of the packet.</p> <h3>print</h3>
<pre>        $packet-&gt;print;
</pre>
<p>Prints the entire packet to the currently selected output filehandle using the master file format mandated by RFC1035.</p> <h3>string</h3>
<pre>        print $packet-&gt;string;
</pre>
<p>Returns a string representation of the packet.</p> <h3>from</h3>
<pre>        print &quot;packet received from &quot;, $packet-&gt;from, &quot;\n&quot;;
</pre>
<p>Returns the IP address from which this packet was received. This method will return undef for user-created packets.</p> <h3>size</h3>
<pre>        print &quot;packet size: &quot;, $packet-&gt;size, &quot; octets\n&quot;;
</pre>
<p>Returns the size of the packet in octets as it was received from a nameserver. This method will return undef for user-created packets (use length($packet-&gt;data) instead).</p> <h3>push</h3>
<pre>        $ancount = $packet-&gt;push( prereq =&gt; $rr );
        $nscount = $packet-&gt;push( update =&gt; $rr );
        $arcount = $packet-&gt;push( additional =&gt; $rr );
        $nscount = $packet-&gt;push( update =&gt; $rr1, $rr2, $rr3 );
        $nscount = $packet-&gt;push( update =&gt; @rr );
</pre>
<p>Adds RRs to the specified section of the packet.</p>
<p>Returns the number of resource records in the specified section.</p>
<p>Section names may be abbreviated to the first three characters.</p> <h3>unique_push</h3>
<pre>        $ancount = $packet-&gt;unique_push( prereq =&gt; $rr );
        $nscount = $packet-&gt;unique_push( update =&gt; $rr );
        $arcount = $packet-&gt;unique_push( additional =&gt; $rr );
        $nscount = $packet-&gt;unique_push( update =&gt; $rr1, $rr2, $rr3 );
        $nscount = $packet-&gt;unique_push( update =&gt; @rr );
</pre>
<p>Adds RRs to the specified section of the packet provided that the RRs are not already present in the same section.</p>
<p>Returns the number of resource records in the specified section.</p>
<p>Section names may be abbreviated to the first three characters.</p> <h3>pop</h3>
<pre>        my $rr = $packet-&gt;pop( 'pre' );
        my $rr = $packet-&gt;pop( 'update' );
        my $rr = $packet-&gt;pop( 'additional' );
</pre>
<p>Removes a single RR from the specified section of the packet.</p> <h3>sign_tsig</h3>
<pre>        $query = Net::DNS::Packet-&gt;new( 'www.example.com', 'A' );
        $query-&gt;sign_tsig(
                $keyfile,
                fudge =&gt; 60
                );
        $reply = $res-&gt;send( $query );
        $reply-&gt;verify( $query ) || die $reply-&gt;verifyerr;
</pre>
<p>Attaches a TSIG resource record object, which will be used to sign the packet (see RFC 2845).</p>
<p>The TSIG record can be customised by optional additional arguments to <b>sign_tsig()</b> or by calling the appropriate Net::DNS::RR::TSIG methods.</p>
<p>If you wish to create a TSIG record using a non-standard algorithm, you will have to create it yourself. In all cases, the TSIG name must uniquely identify the key shared between the parties, and the algorithm name must identify the signing function to be used with the specified key.</p>

<pre>        $tsig = Net::DNS::RR-&gt;new(
                name            =&gt; 'tsig.example',
                type            =&gt; 'TSIG',
                algorithm       =&gt; 'custom-algorithm',
                key             =&gt; '&lt;base64 key text&gt;',
                sig_function    =&gt; sub {
                                          my ($key, $data) = @_;
                                                ...
                                        }
                );
        $query-&gt;sign_tsig( $tsig );
</pre>
<p>The response to an inbound request is signed by presenting the request in place of the key parameter.</p>

<pre>        $response = $request-&gt;reply;
        $response-&gt;sign_tsig( $request, @options );
</pre>
<p>Multi-packet transactions are signed by chaining the <b>sign_tsig()</b> calls together as follows:</p>

<pre>        $opaque = $packet1-&gt;sign_tsig( 'Kexample.+165+13281.private' );
        $opaque = $packet2-&gt;sign_tsig( $opaque );
        $opaque = $packet3-&gt;sign_tsig( $opaque );
</pre>
<p>The opaque intermediate object references returned during multi-packet signing are not intended to be accessed by the end-user application. Any such access is expressly forbidden.</p>
<p>Note that a TSIG record is added to every packet; this implementation does not support the suppressed signature scheme described in RFC2845.</p> <h3>verify and verifyerr</h3>
<pre>        $reply-&gt;verify($query) || die $reply-&gt;verifyerr;
</pre>
<p>Verify TSIG signature of a reply to the corresponding query.</p>

<pre>        $opaque  = $packet1-&gt;verify( $query ) || die $packet1-&gt;verifyerr;
        $opaque  = $packet2-&gt;verify( $opaque );
        $verifed = $packet3-&gt;verify( $opaque ) || die $packet3-&gt;verifyerr;
</pre>
<p>Verify TSIG signature of a multi-packet reply to the corresponding query.</p>
<p>The opaque intermediate object references returned by <b>verify()</b> at each stage will be undefined (Boolean false) if verification fails. Testing at every stage is not necessary, which produces a BADSIG error on the final packet in the absence of more specific information. Access to the objects themselves, if they exist, is expressly forbidden.</p> <h3>sign_sig0</h3>
<p>SIG0 support is provided through the Net::DNS::RR::SIG class. The requisite cryptographic components are not integrated into Net::DNS but reside in the Net::DNS::SEC distribution available from CPAN.</p>

<pre>        $update = Net::DNS::Update-&gt;new('example.com');
        $update-&gt;push( update =&gt; rr_add('foo.example.com A 10.1.2.3'));
        $update-&gt;sign_sig0('Kexample.com+003+25317.private');
</pre>
<p>Execution will be terminated if Net::DNS::SEC is not available.</p> <h3>verify SIG0</h3>
<pre>        $packet-&gt;verify( $keyrr )               || die $packet-&gt;verifyerr;
        $packet-&gt;verify( [$keyrr, ...] )        || die $packet-&gt;verifyerr;
</pre>
<p>Verify SIG0 packet signature against one or more specified KEY RRs.</p> <h3>sigrr</h3>
<pre>        $sigrr = $packet-&gt;sigrr() || die 'unsigned packet';
</pre>
<p>The sigrr method returns the signature RR from a signed packet or undefined if the signature is absent.</p> <h3>truncate</h3>
<p>The truncate method takes a maximum length as argument and then tries to truncate the packet and set the TC bit according to the rules of RFC2181 Section 9.</p>
<p>The smallest length limit that is honoured is 512 octets.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)1997-2000 Michael Fuhr.</p>
<p>Portions Copyright (c)2002-2004 Chris Reinhardt.</p>
<p>Portions Copyright (c)2002-2009 Olaf Kolkman</p>
<p>Portions Copyright (c)2007-2019 Dick Franks</p>
<p>All rights reserved.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::DNS::Header Net::DNS::Question Net::DNS::RR Net::DNS::RR::TSIG RFC1035(4.1) &lt;https://iana.org/go/rfc1035#section-4.1&gt; RFC2136 &lt;https://iana.org/go/rfc2136#section-2&gt; RFC8490 &lt;https://iana.org/go/rfc8490&gt; RFC8945 &lt;https://iana.org/go/rfc8945&gt;</p>
