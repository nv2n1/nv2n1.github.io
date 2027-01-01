---
title: "IO::Socket::INET6(3)"
name: "io-socket-inet6"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-socket-inet6/"
description: "IO::Socket::INET6 – [ DEPRECATED!! ] Object interface for AF_INET/AF_INET6 domain sockets"
---

<p>IO::Socket::INET6 – [ DEPRECATED!! ] Object interface for AF_INET/AF_INET6 domain sockets</p> <h2>SYNOPSIS</h2>
<pre><code>    use IO::Socket::INET6;</code></pre><h2>WARNING</h2>
<p><b>WARNING!! IO-Socket-INET6 is deprecated.</b></p>
<p>IO-Socket-INET6 was now succeeded by Paul Evans' IO::Socket::IP . Please convert old code from IO-Socket-INET6 to IO-Socket-IP.</p> <h2>DESCRIPTION</h2>
<p>&quot;IO::Socket::INET6&quot; provides an object interface to creating and using sockets in either AF_INET or AF_INET6 domains. It is built upon the IO::Socket interface and inherits all the methods defined by IO::Socket.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new ( [ARGS] )</dt> 
<dd>Creates an &quot;IO::Socket::INET6&quot; object, which is a reference to a newly created symbol (see the &quot;Symbol&quot; package). &quot;new&quot; optionally takes arguments, these arguments are in key-value pairs. <p>In addition to the key-value pairs accepted by IO::Socket, &quot;IO::Socket::INET6&quot; provides.</p>  <pre>    Domain      Address family               AF_INET | AF_INET6 | AF_UNSPEC (default)
    PeerAddr    Remote host address          &lt;hostname&gt;[:&lt;port&gt;]
    PeerHost    Synonym for PeerAddr
    PeerPort    Remote port or service       &lt;service&gt;[(&lt;no&gt;)] | &lt;no&gt;
    PeerFlow    Remote flow information
    PeerScope   Remote address scope
    LocalAddr   Local host bind address      hostname[:port]
    LocalHost   Synonym for LocalAddr
    LocalPort   Local host bind port         &lt;service&gt;[(&lt;no&gt;)] | &lt;no&gt;
    LocalFlow   Local host flow information
    LocalScope  Local host address scope
    Proto       Protocol name (or number)    &quot;tcp&quot; | &quot;udp&quot; | ...
    Type        Socket type                  SOCK_STREAM | SOCK_DGRAM | ...
    Listen      Queue size for listen
    ReuseAddr   Set SO_REUSEADDR before binding
    Reuse       Set SO_REUSEADDR before binding (deprecated, prefer ReuseAddr)
    ReusePort   Set SO_REUSEPORT before binding
    Broadcast   Set SO_BROADCAST before binding
    Timeout     Timeout value for various operations
    MultiHomed  Try all addresses for multi-homed hosts
    Blocking    Determine if connection will be blocking mode
    </pre> <p>If &quot;Listen&quot; is defined then a listen socket is created, else if the socket type, which is derived from the protocol, is SOCK_STREAM then <b>connect()</b> is called.</p> <p>Although it is not illegal, the use of &quot;MultiHomed&quot; on a socket which is in non-blocking mode is of little use. This is because the first connect will never fail with a timeout as the connect call will not block.</p> <p>The &quot;PeerAddr&quot; can be a hostname, the IPv6-address on the &quot;2001:800:40:2a05::10&quot; form , or the IPv4-address on the &quot;213.34.234.245&quot; form. The &quot;PeerPort&quot; can be a number or a symbolic service name. The service name might be followed by a number in parenthesis which is used if the service is not known by the system. The &quot;PeerPort&quot; specification can also be embedded in the &quot;PeerAddr&quot; by preceding it with a &quot;:&quot;, and closing the IPv6 address on brackets &quot;[]&quot; if necessary: &quot;124.678.12.34:23&quot;,&quot;[2a05:345f::10]:23&quot;,&quot;any.server.com:23&quot;.</p> <p>If &quot;Domain&quot; is not given, AF_UNSPEC is assumed, that is, both AF_INET and AF_INET6 will be both considered when resolving DNS names. AF_INET6 has priority. If you guess you are in trouble not reaching the peer,(the service is not available via AF_INET6 but AF_INET) you can either try Multihomed (try any address/family until reach) or concrete your address &quot;family&quot; (AF_INET, AF_INET6).</p> <p>If &quot;Proto&quot; is not given and you specify a symbolic &quot;PeerPort&quot; port, then the constructor will try to derive &quot;Proto&quot; from the service name. As a last resort &quot;Proto&quot; &quot;tcp&quot; is assumed. The &quot;Type&quot; parameter will be deduced from &quot;Proto&quot; if not specified.</p> <p>If the constructor is only passed a single argument, it is assumed to be a &quot;PeerAddr&quot; specification.</p> <p>If &quot;Blocking&quot; is set to 0, the connection will be in nonblocking mode. If not specified it defaults to 1 (blocking mode).</p> <p>Examples:</p>  <pre>   $sock = IO::Socket::INET6-&gt;new(PeerAddr =&gt; 'www.perl.org',
                                 PeerPort =&gt; 'http(80)',
                                 Proto    =&gt; 'tcp');
    </pre> <p>Suppose either you have no IPv6 connectivity or www.perl.org has no http service on IPv6. Then,</p> <p>(Trying all address/families until reach)</p>  <pre>   $sock = IO::Socket::INET6-&gt;new(PeerAddr =&gt; 'www.perl.org',
                                 PeerPort =&gt; 'http(80)',
                                 Multihomed =&gt; 1 ,
                                 Proto    =&gt; 'tcp');
    </pre> <p>(Concrete to IPv4 protocol)</p>  <pre>   $sock = IO::Socket::INET6-&gt;new(PeerAddr =&gt; 'www.perl.org',
                                 PeerPort =&gt; 'http(80)',
                                 Domain =&gt; AF_INET ,
                                 Proto    =&gt; 'tcp');
   $sock = IO::Socket::INET6-&gt;new(PeerAddr =&gt; 'localhost:smtp(25)');
   $sock = IO::Socket::INET6-&gt;new(Listen    =&gt; 5,
                                 LocalAddr =&gt; 'localhost',
                                 LocalPort =&gt; 9000,
                                 Proto     =&gt; 'tcp');
   $sock = IO::Socket::INET6-&gt;new('[::1]:25');
   $sock = IO::Socket::INET6-&gt;new(PeerPort  =&gt; 9999,
                                 PeerAddr  =&gt; Socket6::inet_ntop(AF_INET6,in6addr_broadcast),
                                 Proto     =&gt; udp,
                                 LocalAddr =&gt; 'localhost',
                                 Broadcast =&gt; 1 )
                             or die &quot;Can't bind : $@\n&quot;;
 NOTE NOTE NOTE NOTE NOTE NOTE NOTE NOTE NOTE NOTE NOTE NOTE
    </pre> <p>As of VERSION 1.18 all IO::Socket objects have autoflush turned on by default. This was not the case with earlier releases.</p>  <pre> NOTE NOTE NOTE NOTE NOTE NOTE NOTE NOTE NOTE NOTE NOTE NOTE
    </pre> </dd>
</dl> <h3>METHODS</h3>
<dl> 
<dt>accept ()</dt> 
<dd>See IO::Socket::INET.</dd> 
<dt>bind ()</dt> 
<dd>See IO::Socket::INET.</dd> 
<dt>configure ()</dt> 
<dd>This function exists in this module, but I (= Shlomi Fish) don't know what it does, or understand it. It's also not tested anywhere. I'll be happy to be enlightened.</dd> 
<dt>connect ()</dt> 
<dd>See IO::Socket::INET.</dd> 
<dt>sockaddr ()</dt> 
<dd>Return the address part of the sockaddr structure for the socket</dd> 
<dt><b>sockdomain()</b></dt> 
<dd>Returns the domain of the socket - AF_INET or AF_INET6 or whatever.</dd> 
<dt>sockport ()</dt> 
<dd>Return the port number that the socket is using on the local host</dd> 
<dt>sockhost ()</dt> 
<dd>Return the address part of the sockaddr structure for the socket in a text form (&quot;2001:800:40:2a05::10&quot; or &quot;245.245.13.27&quot;)</dd> 
<dt>sockflow ()</dt> 
<dd>Return the flow information part of the sockaddr structure for the socket</dd> 
<dt>sockscope ()</dt> 
<dd>Return the scope identification part of the sockaddr structure for the socket</dd> 
<dt>peeraddr ()</dt> 
<dd>Return the address part of the sockaddr structure for the socket on the peer host</dd> 
<dt>peerport ()</dt> 
<dd>Return the port number for the socket on the peer host.</dd> 
<dt>peerhost ()</dt> 
<dd>Return the address part of the sockaddr structure for the socket on the peer host in a text form (&quot;2001:800:40:2a05::10&quot; or &quot;245.245.13.27&quot;)</dd> 
<dt>peerflow ()</dt> 
<dd>Return the flow information part of the sockaddr structure for the socket on the peer host</dd> 
<dt>peerscope ()</dt> 
<dd>Return the scope identification part of the sockaddr structure for the socket on the peer host</dd>
</dl> <h2>REPOSITORY</h2>
<p>The Subversion repository for this module carrying complete version history and other information is:</p>
<p>&lt;http://svn.berlios.de/svnroot/repos/web-cpan/IO-Socket-INET6/&gt;</p> <h2>SEE ALSO</h2>
<p>Socket,Socket6, IO::Socket</p> <h2>AUTHOR</h2>
<p>This program is based on IO::Socket::INET by Graham Barr &lt;gbarr@pobox.com&gt; and currently maintained by the Perl Porters.</p>
<p>Modified by Rafael Martinez Torres &lt;rafael.martinez@novagnet.com&gt; and Euro6IX project.</p>
<p>Modified further by Shlomi Fish &lt;shlomif@iglu.org.il&gt;, while disclaiming all copyrights.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003- Rafael Martinez Torres &lt;rafael.martinez@novagnet.com&gt;.</p>
<p>Copyright (c) 2003- Euro6IX project.</p>
<p>Copyright (c) 1996-8 Graham Barr &lt;gbarr@pobox.com&gt;.</p>
<p>All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
