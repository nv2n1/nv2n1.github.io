---
title: "Net::DNS::Resolver(3)"
name: "net-dns-resolver"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-resolver/"
description: "Net::DNS::Resolver – DNS resolver class"
---

<p>Net::DNS::Resolver – DNS resolver class</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS;
        $resolver = Net::DNS::Resolver-&gt;new();
        # Perform a lookup, using the searchlist if appropriate.
        $reply = $resolver-&gt;search( 'example.com' );
        # Perform a lookup, without the searchlist
        $reply = $resolver-&gt;query( 'example.com', 'MX' );
        # Perform a lookup, without pre or post-processing
        $reply = $resolver-&gt;send( 'example.com', 'MX', 'IN' );
        # Send a prebuilt query packet
        $query = Net::DNS::Packet-&gt;new( ... );
        $reply = $resolver-&gt;send( $query );</code></pre><h2>DESCRIPTION</h2>
<p>Instances of the Net::DNS::Resolver class represent resolver objects. A program may have multiple resolver objects, each maintaining its own state information such as the nameservers to be queried, whether recursion is desired, etc.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>        # Use the default configuration
        $resolver = Net::DNS::Resolver-&gt;new();
        # Use my own configuration file
        $resolver = Net::DNS::Resolver-&gt;new( config_file =&gt; '/my/dns.conf' );
        # Set options in the constructor
        $resolver = Net::DNS::Resolver-&gt;new(
                        nameservers =&gt; [ '2001:DB8::1', 'ns.example.com' ],
                        recurse     =&gt; 0,
                        debug       =&gt; 1
                        );
</pre>
<p>Returns a resolver object. If no arguments are supplied, new() returns an object having the default configuration.</p>
<p>On Unix and Linux systems, the default values are read from the following files, in the order indicated:</p>

<p><i>/etc/resolv.conf</i>, <i>$HOME</i><i>/.resolv.conf</i>, <i>./.resolv.conf</i></p>
<p>The following keywords are recognised in resolver configuration files:</p>
<dl> 
<dt><b>nameserver</b></dt> 
<dd>IP address of a name server that the resolver should query.</dd> 
<dt><b>domain</b></dt> 
<dd>The domain suffix to be appended to a short non-absolute name.</dd> 
<dt><b>search</b></dt> 
<dd>A space-separated list of domains in the desired search path.</dd> 
<dt><b>options</b></dt> 
<dd>A space-separated list of key:value items.</dd>
</dl>
<p>Except for <i>/etc/resolv.conf</i>, files will only be read if owned by the effective userid running the program. In addition, several environment variables may contain configuration information; see &quot;ENVIRONMENT&quot;.</p>
<p>Note that the domain and searchlist keywords are mutually exclusive. If both are present, the resulting behaviour is unspecified. If neither is present, the domain is determined from the local hostname.</p>
<p>On Windows systems, an attempt is made to determine the system defaults using the registry. Systems with many dynamically configured network interfaces may confuse Net::DNS.</p>
<p>If a custom configuration file is specified at first instantiation, all other configuration files and environment variables are ignored.</p>
<p>Explicit arguments to new() override the corresponding configuration variables. The argument list consists of a sequence of (name=&gt;value) pairs, each interpreted as an invocation of the corresponding method.</p> <h3>print</h3>
<pre>        $resolver-&gt;print;
</pre>
<p>Prints the resolver state on the standard output.</p> <h3>query</h3>
<pre>        $packet = $resolver-&gt;query( 'host' );
        $packet = $resolver-&gt;query( 'host.example.com' );
        $packet = $resolver-&gt;query( '2001:DB8::1' );
        $packet = $resolver-&gt;query( 'example.com', 'MX' );
        $packet = $resolver-&gt;query( 'annotation.example.com', 'TXT', 'IN' );
</pre>
<p>Performs a DNS query for the given name; the search list is not applied. If &quot;defnames&quot; is true, the default domain will be appended to unqualified names.</p>
<p>The record type and class can be omitted; they default to A and IN. If the name looks like an IP address (IPv4 or IPv6), then a query within in-addr.arpa or ip6.arpa will be performed.</p>
<p>Returns a Net::DNS::Packet object, or &quot;undef&quot; if no answers were found. The reason for failure may be determined using errorstring().</p>
<p>If you need to examine the response packet, whether it contains any answers or not, use the send() method instead.</p> <h3>search</h3>
<pre>        $packet = $resolver-&gt;search( 'host' );
        $packet = $resolver-&gt;search( 'host.example.com' );
        $packet = $resolver-&gt;search( '2001:DB8::1' );
        $packet = $resolver-&gt;search( 'example.com', 'MX' );
        $packet = $resolver-&gt;search( 'annotation.example.com', 'TXT', 'IN' );
</pre>
<p>Performs a DNS query for the given name, applying the searchlist if appropriate. The search algorithm is as follows:</p>
<p>If the name contains one or more non-terminal dots, perform an initial query using the unmodified name.</p>
<p>If the number of dots is less than &quot;ndots&quot;, and there is no terminal dot, try appending each suffix in the search list.</p>
<p>The record type and class can be omitted; they default to A and IN. If the name looks like an IP address (IPv4 or IPv6), then a query within in-addr.arpa or ip6.arpa will be performed.</p>
<p>Returns a Net::DNS::Packet object, or &quot;undef&quot; if no answers were found. The reason for failure may be determined using errorstring().</p>
<p>If you need to examine the response packet, whether it contains any answers or not, use the send() method instead.</p> <h3>send</h3>
<pre>        $packet = $resolver-&gt;send( $query );
        $packet = $resolver-&gt;send( 'host.example.com' );
        $packet = $resolver-&gt;send( '2001:DB8::1' );
        $packet = $resolver-&gt;send( 'example.com', 'MX' );
        $packet = $resolver-&gt;send( 'annotation.example.com', 'TXT', 'IN' );
</pre>
<p>Performs a DNS query for the given name. Neither the searchlist nor the default domain will be appended.</p>
<p>The argument list can be either a pre-built query Net::DNS::Packet or a list of strings. The record type and class can be omitted; they default to A and IN. If the name looks like an IP address (IPv4 or IPv6), then a query within in-addr.arpa or ip6.arpa will be performed.</p>
<p>Returns a Net::DNS::Packet object whether there were any answers or not. Use &quot;$packet-&gt;header-&gt;ancount&quot; or &quot;$packet-&gt;answer&quot; to find out if there were any records in the answer section. Returns &quot;undef&quot; if no response was received.</p> <h3>axfr</h3>
<pre>        @zone = $resolver-&gt;axfr();
        @zone = $resolver-&gt;axfr( 'example.com' );
        @zone = $resolver-&gt;axfr( 'example.com', 'IN' );
        $iterator = $resolver-&gt;axfr();
        $iterator = $resolver-&gt;axfr( 'example.com' );
        $iterator = $resolver-&gt;axfr( 'example.com', 'IN' );
        $rr = $iterator-&gt;();
</pre>
<p>Performs a zone transfer using the resolver nameservers list, attempted in the order listed.</p>
<p>If the zone is omitted, it defaults to the first zone listed in the resolver search list.</p>
<p>If the class is omitted, it defaults to IN.</p>
<p>When called in list context, axfr() returns a list of Net::DNS::RR objects. The redundant SOA record that terminates the zone transfer is not returned to the caller.</p>
<p>In deferrence to RFC1035(6.3), a complete zone transfer is expected to return all records in the zone or nothing at all. When no resource records are returned by axfr(), the reason for failure may be determined using errorstring().</p>
<p>Here is an example that uses a timeout and TSIG verification:</p>

<pre>        $resolver-&gt;tcp_timeout( 10 );
        $resolver-&gt;tsig( $keyfile );
        @zone = $resolver-&gt;axfr( 'example.com' );
        foreach $rr (@zone) {
                $rr-&gt;print;
        }
</pre>
<p>When called in scalar context, axfr() returns an iterator object. Each invocation of the iterator returns a single Net::DNS::RR or &quot;undef&quot; when the zone is exhausted.</p>
<p>An exception is raised if the zone transfer can not be completed.</p>
<p>The redundant SOA record that terminates the zone transfer is not returned to the caller.</p>
<p>Here is the example above, implemented using an iterator:</p>

<pre>        $resolver-&gt;tcp_timeout( 10 );
        $resolver-&gt;tsig( $keyfile );
        $iterator = $resolver-&gt;axfr( 'example.com' );
        while ( $rr = $iterator-&gt;() ) {
                $rr-&gt;print;
        }
</pre> <h3>bgsend</h3>
<pre>        $handle = $resolver-&gt;bgsend( $packet ) || die $resolver-&gt;errorstring;
        $handle = $resolver-&gt;bgsend( 'host.example.com' );
        $handle = $resolver-&gt;bgsend( '2001:DB8::1' );
        $handle = $resolver-&gt;bgsend( 'example.com', 'MX' );
        $handle = $resolver-&gt;bgsend( 'annotation.example.com', 'TXT', 'IN' );
</pre>
<p>Performs a background DNS query for the given name and returns immediately without waiting for the response. The program can then perform other tasks while awaiting the response from the nameserver.</p>
<p>The argument list can be either a Net::DNS::Packet object or a list of strings. The record type and class can be omitted; they default to A and IN. If the name looks like an IP address (IPv4 or IPv6), then a query within in-addr.arpa or ip6.arpa will be performed.</p>
<p>Returns an opaque handle which is passed to subsequent invocations of the bgbusy() and bgread() methods. Errors are indicated by returning &quot;undef&quot; in which case the reason for failure may be determined using errorstring().</p>
<p>The response Net::DNS::Packet object is obtained by calling bgread().</p>
<p><b>BEWARE</b>: Programs should make no assumptions about the nature of the handles returned by bgsend() which should be used strictly as described here.</p> <h3>bgread</h3>
<pre>        $handle = $resolver-&gt;bgsend( 'www.example.com' );
        $packet = $resolver-&gt;bgread($handle);
</pre>
<p>Reads the response following a background query. The argument is the handle returned by bgsend().</p>
<p>Returns a Net::DNS::Packet object or &quot;undef&quot; if no response was received before the timeout interval expired.</p> <h3>bgbusy</h3>
<pre>        $handle = $resolver-&gt;bgsend( 'foo.example.com' );
        while ($resolver-&gt;bgbusy($handle)) {
                ...
        }
        $packet = $resolver-&gt;bgread($handle);
</pre>
<p>Returns true while awaiting the response or for the transaction to time out. The argument is the handle returned by bgsend().</p>
<p>Truncated UDP packets will be retried transparently using TCP while continuing to assert busy to the caller.</p> <h3>debug</h3>
<pre>        print 'debug flag: ', $resolver-&gt;debug, &quot;\n&quot;;
        $resolver-&gt;debug(1);
</pre>
<p>Get or set the debug flag. If set, calls to search(), query(), and send() will print debugging information on the standard output. The default is false.</p> <h3>defnames</h3>
<pre>        print 'defnames flag: ', $resolver-&gt;defnames, &quot;\n&quot;;
        $resolver-&gt;defnames(0);
</pre>
<p>Get or set the defnames flag. If true, calls to query() will append the default domain to resolve names that are not fully qualified. The default is true.</p> <h3>dnsrch</h3>
<pre>        print 'dnsrch flag: ', $resolver-&gt;dnsrch, &quot;\n&quot;;
        $resolver-&gt;dnsrch(0);
</pre>
<p>Get or set the dnsrch flag. If true, calls to search() will apply the search list to resolve names that are not fully qualified. The default is true.</p> <h3>domain</h3>
<pre>        $domain = $resolver-&gt;domain;
        $resolver-&gt;domain( 'domain.example' );
</pre>
<p>Gets or sets the resolver default domain.</p> <h3>igntc</h3>
<pre>        print 'igntc flag: ', $resolver-&gt;igntc, &quot;\n&quot;;
        $resolver-&gt;igntc(1);
</pre>
<p>Get or set the igntc flag. If true, truncated packets will be ignored. If false, the query will be retried using TCP. The default is false.</p> <h3>nameserver, nameservers</h3>
<pre>        @nameservers = $resolver-&gt;nameservers();
        $resolver-&gt;nameservers( '2001:DB8::1', '192.0.2.1' );
        $resolver-&gt;nameservers( 'ns.domain.example.' );
</pre>
<p>Gets or sets the nameservers to be queried.</p>
<p>Also see the IPv6 transport notes below</p> <h3>persistent_tcp</h3>
<pre>        print 'Persistent TCP flag: ', $resolver-&gt;persistent_tcp, &quot;\n&quot;;
        $resolver-&gt;persistent_tcp(1);
</pre>
<p>Get or set the persistent TCP setting. If true, Net::DNS will keep a TCP socket open for each host:port to which it connects. This is useful if you are using TCP and need to make a lot of queries or updates to the same nameserver.</p>
<p>The default is false unless you are running a SOCKSified Perl, in which case the default is true.</p> <h3>persistent_udp</h3>
<pre>        print 'Persistent UDP flag: ', $resolver-&gt;persistent_udp, &quot;\n&quot;;
        $resolver-&gt;persistent_udp(1);
</pre>
<p>Get or set the persistent UDP setting. If true, a Net::DNS resolver will use the same UDP socket for all queries within each address family.</p>
<p>This avoids the cost of creating and tearing down UDP sockets, but also defeats source port randomisation.</p> <h3>port</h3>
<pre>        print 'sending queries to port ', $resolver-&gt;port, &quot;\n&quot;;
        $resolver-&gt;port(9732);
</pre>
<p>Gets or sets the port to which queries are sent. Convenient for nameserver testing using a non-standard port. The default is port 53.</p> <h3>recurse</h3>
<pre>        print 'recursion flag: ', $resolver-&gt;recurse, &quot;\n&quot;;
        $resolver-&gt;recurse(0);
</pre>
<p>Get or set the recursion flag. If true, this will direct nameservers to perform a recursive query. The default is true.</p> <h3>retrans</h3>
<pre>        print 'retrans interval: ', $resolver-&gt;retrans, &quot;\n&quot;;
        $resolver-&gt;retrans(3);
</pre>
<p>Get or set the retransmission interval The default is 5 seconds.</p> <h3>retry</h3>
<pre>        print 'number of tries: ', $resolver-&gt;retry, &quot;\n&quot;;
        $resolver-&gt;retry(2);
</pre>
<p>Get or set the number of times to try the query. The default is 4.</p> <h3>searchlist</h3>
<pre>        @searchlist = $resolver-&gt;searchlist;
        $resolver-&gt;searchlist( 'a.example', 'b.example', 'c.example' );
</pre>
<p>Gets or sets the resolver search list.</p> <h3>srcaddr</h3>
<pre>        $resolver-&gt;srcaddr('2001::DB8::1');
</pre>
<p>Sets the source address from which queries are sent. Convenient for forcing queries from a specific interface on a multi-homed host. The default is to use any local address.</p> <h3>srcport</h3>
<pre>        $resolver-&gt;srcport(5353);
</pre>
<p>Sets the port from which queries are sent. The default is 0, meaning any port.</p> <h3>tcp_timeout</h3>
<pre>        print 'TCP timeout: ', $resolver-&gt;tcp_timeout, &quot;\n&quot;;
        $resolver-&gt;tcp_timeout(10);
</pre>
<p>Get or set the TCP timeout in seconds. The default is 120 seconds (2 minutes).</p> <h3>udp_timeout</h3>
<pre>        print 'UDP timeout: ', $resolver-&gt;udp_timeout, &quot;\n&quot;;
        $resolver-&gt;udp_timeout(10);
</pre>
<p>Get or set the <b>bgsend()</b> UDP timeout in seconds. The default is 30 seconds.</p> <h3>udppacketsize</h3>
<pre>        print &quot;udppacketsize: &quot;, $resolver-&gt;udppacketsize, &quot;\n&quot;;
        $resolver-&gt;udppacketsize(2048);
</pre>
<p>Get or set the UDP packet size. If set to a value not less than the default DNS packet size, an EDNS extension will be added indicating support for large UDP datagrams.</p> <h3>usevc</h3>
<pre>        print 'usevc flag: ', $resolver-&gt;usevc, &quot;\n&quot;;
        $resolver-&gt;usevc(1);
</pre>
<p>Get or set the usevc flag. If true, queries will be performed using virtual circuits (TCP) instead of datagrams (UDP). The default is false.</p> <h3>replyfrom</h3>
<pre>        print 'last response was from: ', $resolver-&gt;replyfrom, &quot;\n&quot;;
</pre>
<p>Returns the IP address from which the most recent packet was received in response to a query.</p> <h3>errorstring</h3>
<pre>        print 'query status: ', $resolver-&gt;errorstring, &quot;\n&quot;;
</pre>
<p>Returns a string containing error information from the most recent DNS protocol interaction. errorstring() is meaningful only when interrogated immediately after the corresponding method call.</p> <h3>dnssec</h3>
<pre>        print &quot;dnssec flag: &quot;, $resolver-&gt;dnssec, &quot;\n&quot;;
        $resolver-&gt;dnssec(0);
</pre>
<p>The dnssec flag causes the resolver to transmit DNSSEC queries and to add a EDNS0 record as required by RFC2671 and RFC3225. The actions of, and response from, the remote nameserver is determined by the settings of the AD and CD flags.</p>
<p>Calling the dnssec() method with a non-zero value will also set the UDP packet size to the default value of 2048. If that is too small or too big for your environment, you should call the udppacketsize() method immediately after.</p>

<pre>        $resolver-&gt;dnssec(1);
        $resolver-&gt;udppacketsize(1250); # adjust UDP packet size
</pre>
<p>A fatal exception will be raised if the dnssec() method is called but the Net::DNS::SEC library has not been installed.</p> <h3>adflag</h3>
<pre>        $resolver-&gt;dnssec(1);
        $resolver-&gt;adflag(1);
        print &quot;authentication desired flag: &quot;, $resolver-&gt;adflag, &quot;\n&quot;;
</pre>
<p>Gets or sets the AD bit for dnssec queries. This bit indicates that the caller is interested in the returned AD (authentic data) bit but does not require any dnssec RRs to be included in the response. The default value is false.</p> <h3>cdflag</h3>
<pre>        $resolver-&gt;dnssec(1);
        $resolver-&gt;cdflag(1);
        print &quot;checking disabled flag: &quot;, $resolver-&gt;cdflag, &quot;\n&quot;;
</pre>
<p>Gets or sets the CD bit for dnssec queries. This bit indicates that authentication by upstream nameservers should be suppressed. Any dnssec RRs required to execute the authentication procedure should be included in the response. The default value is false.</p> <h3>tsig</h3>
<pre>        $resolver-&gt;tsig( $keyfile );
        $resolver-&gt;tsig( $keyfile, fudge =&gt; 60 );
        $resolver-&gt;tsig( undef );
</pre>
<p>Set the TSIG record used to automatically sign outgoing queries, zone transfers and updates. Automatic signing is disabled if called with undefined arguments.</p>
<p>The default resolver behaviour is not to sign any packets. You must call this method to set the key if you would like the resolver to sign and verify packets automatically.</p>
<p>Packets can also be signed manually; see the Net::DNS::Packet and Net::DNS::Update manual pages for examples. TSIG records in manually-signed packets take precedence over those that the resolver would add automatically.</p> <h2>ENVIRONMENT</h2>
<p>The following environment variables can also be used to configure the resolver:</p> <h3>RES_NAMESERVERS</h3>
<pre>        # Bourne Shell
        RES_NAMESERVERS=&quot;2001:DB8::1 192.0.2.1&quot;
        export RES_NAMESERVERS
        # C Shell
        setenv RES_NAMESERVERS &quot;2001:DB8::1 192.0.2.1&quot;
</pre>
<p>A space-separated list of nameservers to query.</p> <h3>RES_SEARCHLIST</h3>
<pre>        # Bourne Shell
        RES_SEARCHLIST=&quot;a.example.com b.example.com c.example.com&quot;
        export RES_SEARCHLIST
        # C Shell
        setenv RES_SEARCHLIST &quot;a.example.com b.example.com c.example.com&quot;
</pre>
<p>A space-separated list of domains to put in the search list.</p> <h3>LOCALDOMAIN</h3>
<pre>        # Bourne Shell
        LOCALDOMAIN=example.com
        export LOCALDOMAIN
        # C Shell
        setenv LOCALDOMAIN example.com
</pre>
<p>The default domain.</p> <h3>RES_OPTIONS</h3>
<pre>        # Bourne Shell
        RES_OPTIONS=&quot;retrans:3 retry:2 inet6&quot;
        export RES_OPTIONS
        # C Shell
        setenv RES_OPTIONS &quot;retrans:3 retry:2 inet6&quot;
</pre>
<p>A space-separated list of resolver options to set. Options that take values are specified as &quot;option:value&quot;.</p> <h2>IPv4 TRANSPORT</h2>
<p>The force_v4(), force_v6(), prefer_v4(), and prefer_v6() methods with non-zero argument may be used to configure transport selection.</p>
<p>The behaviour of the nameserver() method illustrates the transport selection mechanism. If, for example, IPv4 transport has been forced, the nameserver() method will only return IPv4 addresses:</p>

<pre>        $resolver-&gt;nameservers( '192.0.2.1', '192.0.2.2', '2001:DB8::3' );
        $resolver-&gt;force_v4(1);
        print join ' ', $resolver-&gt;nameservers();
</pre>
<p>will print</p>

<pre>        192.0.2.1 192.0.2.2
</pre> <h2>CUSTOMISED RESOLVERS</h2>
<p>Net::DNS::Resolver is actually an empty subclass. At compile time a super class is chosen based on the current platform. A side benefit of this allows for easy modification of the methods in Net::DNS::Resolver. You can simply add a method to the namespace!</p>
<p>For example, if we wanted to cache lookups:</p>

<pre>        package Net::DNS::Resolver;
        my %cache;
        sub send {
                my ( $self, @q ) = @_;
                return $cache{&quot;@q&quot;} ||= $self-&gt;SUPER::send(@q);
        }
</pre> <h2>COPYRIGHT</h2>
<p>Copyright (c)1997-2000 Michael Fuhr.</p>
<p>Portions Copyright (c)2002-2004 Chris Reinhardt.</p>
<p>Portions Copyright (c)2005 Olaf M. Kolkman, NLnet Labs.</p>
<p>Portions Copyright (c)2014,2015 Dick Franks.</p>
<p>All rights reserved.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::DNS::Packet Net::DNS::Header Net::DNS::Question Net::DNS::RR <b><a href="/docs/linux/man/5-resolver/">resolver</a></b>(5) RFC1034 &lt;https://iana.org/go/rfc1034&gt; RFC1035 &lt;https://iana.org/go/rfc1035&gt;</p>
