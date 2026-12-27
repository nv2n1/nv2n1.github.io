---
title: "IO::Socket::INET(3)"
name: "io-socket-inet"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-socket-inet/"
description: "IO::Socket::INET – Object interface for AF_INET domain sockets"
---

<p>IO::Socket::INET – Object interface for AF_INET domain sockets</p> <h2>SYNOPSIS</h2>
<pre><code>    use IO::Socket::INET;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;IO::Socket::INET&quot; provides an object interface to creating and using sockets in the AF_INET domain. It is built upon the IO::Socket interface and inherits all the methods defined by IO::Socket.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new ( [ARGS] )</dt> 
<dd>Creates an &quot;IO::Socket::INET&quot; object, which is a reference to a newly created symbol (see the Symbol package). &quot;new&quot; optionally takes arguments, these arguments are in key-value pairs. <p>In addition to the key-value pairs accepted by IO::Socket, &quot;IO::Socket::INET&quot; provides.</p>  <pre> PeerAddr    Remote host address          &lt;hostname&gt;[:&lt;port&gt;]
 PeerHost    Synonym for PeerAddr
 PeerPort    Remote port or service       &lt;service&gt;[(&lt;no&gt;)] | &lt;no&gt;
 LocalAddr   Local host bind address      hostname[:port]
 LocalHost   Synonym for LocalAddr
 LocalPort   Local host bind port         &lt;service&gt;[(&lt;no&gt;)] | &lt;no&gt;
 Proto       Protocol name (or number)    &quot;tcp&quot; | &quot;udp&quot; | ...
 Type        Socket type              SOCK_STREAM | SOCK_DGRAM | ...
 Listen      Queue size for listen
 ReuseAddr   Set SO_REUSEADDR before binding
 Reuse       Set SO_REUSEADDR before binding (deprecated,
                                              prefer ReuseAddr)
 ReusePort   Set SO_REUSEPORT before binding
 Broadcast   Set SO_BROADCAST before binding
 Timeout     Timeout value for various operations
 MultiHomed  Try all addresses for multi-homed hosts
 Blocking    Determine if connection will be blocking mode
    </pre> <p>If &quot;Listen&quot; is defined then a listen socket is created, else if the socket type, which is derived from the protocol, is SOCK_STREAM then <b>connect()</b> is called. If the &quot;Listen&quot; argument is given, but false, the queue size will be set to 5.</p> <p>Although it is not illegal, the use of &quot;MultiHomed&quot; on a socket which is in non-blocking mode is of little use. This is because the first connect will never fail with a timeout as the connect call will not block.</p> <p>The &quot;PeerAddr&quot; can be a hostname or the IP-address on the &quot;xx.xx.xx.xx&quot; form. The &quot;PeerPort&quot; can be a number or a symbolic service name. The service name might be followed by a number in parenthesis which is used if the service is not known by the system. The &quot;PeerPort&quot; specification can also be embedded in the &quot;PeerAddr&quot; by preceding it with a &quot;:&quot;.</p> <p>If &quot;Proto&quot; is not given and you specify a symbolic &quot;PeerPort&quot; port, then the constructor will try to derive &quot;Proto&quot; from the service name. As a last resort &quot;Proto&quot; &quot;tcp&quot; is assumed. The &quot;Type&quot; parameter will be deduced from &quot;Proto&quot; if not specified.</p> <p>If the constructor is only passed a single argument, it is assumed to be a &quot;PeerAddr&quot; specification.</p> <p>If &quot;Blocking&quot; is set to 0, the connection will be in nonblocking mode. If not specified it defaults to 1 (blocking mode).</p> <p>Examples:</p>  <pre>   $sock = IO::Socket::INET-&gt;new(PeerAddr =&gt; 'www.perl.org',
                                 PeerPort =&gt; 'http(80)',
                                 Proto    =&gt; 'tcp');
   $sock = IO::Socket::INET-&gt;new(PeerAddr =&gt; 'localhost:smtp(25)');
   $sock = IO::Socket::INET-&gt;new(Listen    =&gt; 5,
                                 LocalAddr =&gt; 'localhost',
                                 LocalPort =&gt; 9000,
                                 Proto     =&gt; 'tcp');
   $sock = IO::Socket::INET-&gt;new('127.0.0.1:25');
   $sock = IO::Socket::INET-&gt;new(
                           PeerPort  =&gt; 9999,
                           PeerAddr  =&gt; inet_ntoa(INADDR_BROADCAST),
                           Proto     =&gt; 'udp',
                           LocalAddr =&gt; 'localhost',
                           Broadcast =&gt; 1 ) 
                       or die &quot;Can't bind : $IO::Socket::errstr\n&quot;;
    </pre> <p>If the constructor fails it will return &quot;undef&quot; and set the $IO::Socket::errstr package variable to contain an error message.</p>  <pre>    $sock = IO::Socket::INET-&gt;new(...)
        or die &quot;Cannot create socket - $IO::Socket::errstr\n&quot;;
    </pre> <p>For legacy reasons the error message is also set into the global $@ variable, and you may still find older code which looks here instead.</p>  <pre>    $sock = IO::Socket::INET-&gt;new(...)
        or die &quot;Cannot create socket - $@\n&quot;;
    </pre> </dd>
</dl> <h3>METHODS</h3>
<dl> 
<dt>sockaddr ()</dt> 
<dd>Return the address part of the sockaddr structure for the socket</dd> 
<dt>sockport ()</dt> 
<dd>Return the port number that the socket is using on the local host</dd> 
<dt>sockhost ()</dt> 
<dd>Return the address part of the sockaddr structure for the socket in a text form xx.xx.xx.xx</dd> 
<dt>peeraddr ()</dt> 
<dd>Return the address part of the sockaddr structure for the socket on the peer host</dd> 
<dt>peerport ()</dt> 
<dd>Return the port number for the socket on the peer host.</dd> 
<dt>peerhost ()</dt> 
<dd>Return the address part of the sockaddr structure for the socket on the peer host in a text form xx.xx.xx.xx</dd>
</dl> <h2>SEE ALSO</h2>
<p>Socket, IO::Socket</p> <h2>AUTHOR</h2>
<p>Graham Barr. Currently maintained by the Perl Porters. Please report all bugs at &lt;https://github.com/Perl/perl5/issues&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1996-8 Graham Barr &lt;gbarr@pobox.com&gt;. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
