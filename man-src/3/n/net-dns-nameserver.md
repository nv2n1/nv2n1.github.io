---
title: "Net::DNS::Nameserver(3)"
name: "net-dns-nameserver"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-nameserver/"
description: "Net::DNS::Nameserver – DNS server class"
---

<p>Net::DNS::Nameserver – DNS server class</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS::Nameserver;
        my $nameserver = Net::DNS::Nameserver-&gt;new(
                        LocalAddr       =&gt; ['::1', '127.0.0.1'],
                        LocalPort       =&gt; 15353,
                        ZoneFile        =&gt; 'filename'
                        );
        my $nameserver = Net::DNS::Nameserver-&gt;new(
                        LocalAddr       =&gt; '10.1.2.3',
                        LocalPort       =&gt; 15353,
                        ReplyHandler    =&gt; \&amp;reply_handler
                        );
        $nameserver-&gt;start_server($timeout);
        $nameserver-&gt;stop_server;</code></pre><h2>DESCRIPTION</h2>
<p>Net::DNS::Nameserver offers a simple mechanism for instantiation of customised DNS server objects intended to provide test responses to queries emanating from a client resolver.</p>
<p>It is not, nor will it ever be, a general-purpose DNS nameserver implementation.</p>
<p>See &quot;EXAMPLES&quot; below for further details.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>        $nameserver = Net::DNS::Nameserver-&gt;new(
                        LocalAddr       =&gt; ['::1', '127.0.0.1'],
                        LocalPort       =&gt; 15353,
                        ZoneFile        =&gt; &quot;filename&quot;
                        );
        $nameserver = Net::DNS::Nameserver-&gt;new(
                        LocalAddr       =&gt; '10.1.2.3',
                        LocalPort       =&gt; 15353,
                        ReplyHandler    =&gt; \&amp;reply_handler,
                        Verbose         =&gt; 1,
                        Truncate        =&gt; 0
                        );
</pre>
<p>Instantiates a Net::DNS::Nameserver object. An exception is raised if the object could not be created.</p>
<p>Each instance is configured using the following optional arguments:</p>
<dl> 
<dt>LocalAddr</dt> 
<dd>IP address on which to listen. Defaults to the local loopback address.</dd> 
<dt>LocalPort</dt> 
<dd>Port on which to listen.</dd> 
<dt>ZoneFile</dt> 
<dd>Name of file containing RRs accessed using the internal reply-handling subroutine.</dd> 
<dt>ReplyHandler</dt> 
<dd>Reference to customised reply-handling subroutine.</dd> 
<dt>NotifyHandler</dt> 
<dd>Reference to reply-handling subroutine for queries with opcode NOTIFY (RFC1996).</dd> 
<dt>UpdateHandler</dt> 
<dd>Reference to reply-handling subroutine for queries with opcode UPDATE (RFC2136).</dd> 
<dt>Verbose</dt> 
<dd>Report internal activity. Defaults to 0 (off).</dd> 
<dt>Truncate</dt> 
<dd>Truncates UDP packets that are too big for the reply. Defaults to 1 (on).</dd>
</dl>
<p>The LocalAddr attribute may alternatively be specified as an array of IP addresses to listen to.</p>
<p>The ReplyHandler subroutine is passed the query name, query class, query type, peerhost, query record, and connection descriptor. It must either return the response code and references to the answer, authority, and additional sections of the response, or undef to leave the query unanswered. Common response codes are:</p>
<dl> 
<dt>NOERROR</dt> 
<dd>No error</dd> 
<dt>FORMERR</dt> 
<dd>Format error</dd> 
<dt>SERVFAIL</dt> 
<dd>Server failure</dd> 
<dt>NXDOMAIN</dt> 
<dd>Non-existent domain (name doesn't exist)</dd> 
<dt>NOTIMP</dt> 
<dd>Not implemented</dd> 
<dt>REFUSED</dt> 
<dd>Query refused</dd>
</dl>
<p>For advanced usage it may also contain a headermask containing an hashref with the settings for the &quot;aa&quot;, &quot;ra&quot;, and &quot;ad&quot; header bits. The argument is of the form: 	{ad =&gt; 1, aa =&gt; 0, ra =&gt; 1}</p>
<p>EDNS options may be specified in a similar manner using the optionmask: 	{$optioncode =&gt; $value, $optionname =&gt; $value}</p>
<p>See RFC1035 and IANA DNS parameters file for more information:</p>
<p>The nameserver will listen for both UDP and TCP connections. On linux and other Unix-like systems, unprivileged users are denied access to ports below 1024.</p>
<p>UDP reply truncation functionality was introduced in Net::DNS 0.66. The size limit is determined by the EDNS0 size advertised in the query, otherwise 512 is used. If you want to do packet truncation yourself you should set Truncate=&gt;0 and truncate the reply packet in the code of the ReplyHandler.</p> <h3>start_server</h3>
<pre>        $ns-&gt;start_server( &lt;TIMEOUT_IN_SECONDS&gt; );
</pre>
<p>Starts a server process for each of the specified UDP and TCP sockets which continuously responds to user connections.</p>
<p>The timeout parameter specifies the time the server is to remain active. If called with no parameter a default timeout of 10 minutes is applied.</p> <h3>stop_server</h3>
<pre>        $ns-&gt;stop_server();
</pre>
<p>Terminates all server processes in an orderly fashion.</p> <h2>EXAMPLES</h2> <h3>Example 1: Test script with embedded nameserver</h3>
<p>The following example is a self-contained test script which queries DNS zonefile data served by an embedded Net::DNS::Nameserver instance.</p>

<pre>        use strict;
        use warnings;
        use Test::More;
        plan skip_all =&gt; 'Net::DNS::Nameserver not available'
                        unless eval { require Net::DNS::Nameserver }
                        and Net::DNS::Nameserver-&gt;can('start_server');
        plan tests =&gt; 2;
        my $resolver = Net::DNS::Resolver-&gt;new(
                        nameserver =&gt; ['::1', '127.0.0.1'],
                        port       =&gt; 15353
                        );
        
        my $ns = Net::DNS::Nameserver-&gt;new(
                        LocalAddr =&gt; [$resolver-&gt;nameserver],
                        LocalPort =&gt; $resolver-&gt;port,
                        Verbose   =&gt; 0,
                        ZoneFile  =&gt; \*DATA
                        ) or die &quot;couldn't create nameserver object&quot;;
        $ns-&gt;start_server(10);
        my $reply = $resolver-&gt;send(qw(example.com SOA));
        is( ref($reply), 'Net::DNS::Packet', 'received reply packet' );
        my ($rr) = $reply-&gt;answer;
        is( $rr-&gt;type, 'SOA', 'answer contains SOA record' );
        $ns-&gt;stop_server();
        exit;
        __DATA__
        $ORIGIN example.com.
        @       IN SOA  mname rname 2023 2h 1h 2w 1h
        www     IN A    93.184.216.34
</pre> <h3>Example 2: Free-standing customised DNS nameserver</h3>
<p>The following example will listen on port 15353 and respond to all queries for A records with the IP address 10.1.2.3. All other queries will be answered with NXDOMAIN.	 Authority and additional sections are left empty. The $peerhost variable catches the IP address of the peer host, so that additional filtering on a per-host basis may be applied.</p>

<pre>        use strict;
        use warnings;
        use Net::DNS::Nameserver;
        sub reply_handler {
                my ( $qname, $qclass, $qtype, $peerhost, $query, $conn ) = @_;
                my ( $rcode, @ans, @auth, @add );
                print &quot;Received query from $peerhost to &quot; . $conn-&gt;{sockhost} . &quot;\n&quot;;
                $query-&gt;print;
                if ( $qtype eq &quot;A&quot; &amp;&amp; $qname eq &quot;foo.example.com&quot; ) {
                        my ( $ttl, $rdata ) = ( 3600, &quot;10.1.2.3&quot; );
                        my $rr = Net::DNS::RR-&gt;new(&quot;$qname $ttl $qclass $qtype $rdata&quot;);
                        push @ans, $rr;
                        $rcode = &quot;NOERROR&quot;;
                } elsif ( $qname eq &quot;foo.example.com&quot; ) {
                        $rcode = &quot;NOERROR&quot;;
                } else {
                        $rcode = &quot;NXDOMAIN&quot;;
                }
                # mark the answer as authoritative (by setting the 'aa' flag)
                my $headermask = {aa =&gt; 1};
                # specify EDNS options  { option =&gt; value }
                my $optionmask = {};
                return ( $rcode, \@ans, \@auth, \@add, $headermask, $optionmask );
        }
        my $ns = Net::DNS::Nameserver-&gt;new(
                        LocalPort    =&gt; 15353,
                        ReplyHandler =&gt; \&amp;reply_handler,
                        Verbose      =&gt; 1
                        ) or die &quot;couldn't create nameserver object&quot;;
        $ns-&gt;start_server(60);
        exit;   # leaving nameserver processes running for 60 seconds
</pre> <h2>BUGS</h2>
<p>Limitations in perl make it impossible to guarantee that replies to UDP queries from Net::DNS::Nameserver are sent from the IP-address to which the query was directed, the source address being chosen by the operating system based upon its notion of &quot;closest address&quot;. This limitation is mitigated to some extent by creating a separate socket and subprocess for each IP address.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)2000 Michael Fuhr.</p>
<p>Portions Copyright (c)2002-2004 Chris Reinhardt.</p>
<p>Portions Copyright (c)2005 Robert Martin-Legene.</p>
<p>Portions Copyright (c)2005-2009 O.M.Kolkman, RIPE NCC.</p>
<p>Portions Copyright (c)2017-2024 R.W.Franks.</p>
<p>All rights reserved.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::DNS::Resolver Net::DNS::Packet Net::DNS::Update Net::DNS::Header Net::DNS::Question Net::DNS::RR</p>
