---
title: "Net::SIP::SocketPool(3)"
name: "net-sip-socketpool"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-sip-socketpool/"
description: "Net::SIP:::SocketPool – manage sockets related to a leg"
---

<p>Net::SIP:::SocketPool – manage sockets related to a leg</p> <h2>SYNOPSIS</h2>
<pre><code>  my $pool = Net::SIP::SocketPool-&gt;new(...)
  $pool-&gt;sendto($packet, [ip,port,family], \&amp;callback)</code></pre><h2>DESCRIPTION</h2>
<p><b>SocketPool</b> manages a collection of sockets associated with a <b>Leg</b>. This is usually an unconnected socket (i.e. UDP or TCP listen socket) and mayby some connected sockets. While in UDP a packet can be received and sent using an unconnected socket this is not possible in TCP and therefore these connected socket have to be maintained somehow. Also, it is expected in TCP that a response will be sent back through the same TCP connection as the request came in, if possible.</p>
<p><b>SocketPool</b> is usually not used directly but will be created when a new <b>Leg</b> gets created.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new (PROTO, FD, DST, CONNECTED, [TLS])</dt> 
<dd>The constructer creates a new <b>SocketPool</b> for protocol <b>PROTO</b> (&quot;udp&quot;, &quot;tcp&quot; or &quot;tls&quot;) with <b>FD</b> as the master socket. If <b>CONNECTED</b> is true this master socket is connected and <b>DST</b> will in this case be interpreted as the peer of the socket. But a connected master socket makes only sense for UDP and only if the communication should be limited to specific party, like an outgoing SIP proxy. In the common case that <b>CONNECTED</b> is false the optional <b>DST</b> given as &quot;[ip, port, family]&quot; will be interpreted as restriction for the communication, i.e. it will be forced as destination in <b>sendto</b> no matter what was given and it will be checked that any received data origin from the expected peer <b>DST</b>. <p>With the optional <b>TLS</b> argument a hash can be givevn wth arguments used in creation of the IO::Socket::SSL objects when &lt;PROTO&gt; is &quot;tls&quot;. This typically includes location of the certificate and key with &quot;SSL_cert_file&quot; and &quot;SSL_key_file&quot;. These arguments will be used for both server and client SSL sockets which also means that the certificate configured as server certificates will also be used as client certificates if the peer requires authentication with client certificates. The special argument &quot;verify_client&quot; in <b>TLS</b> can be used to require authentication with client certificates by the peer. It can be set to 0 for no client certificates, -1 for optional and 1 for required client certificates.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>sendto(PKT, DST, CALLBACK)</dt> 
<dd>This method is used indirectly from <b>Leg::deliver</b> to deliver a new packet to its destinination. <p>This will deliver the Net::SIP::Packet <b>PKT</b> to the target <b>DST</b> given as hash with &quot;addr&quot;, &quot;port&quot;, &quot;family&quot; and will invoke <b>CALLBACK</b> when done. Callback can be anything accepted by <b>invoke_callback</b> from Net::SIP::Util.</p> <p>With TCP the <b>SocketPool</b> will try to find an existing connected socket to the target first before creating a new one. For response packets it will prefer the socket where the request packet came in, if possible.</p> <p>With UDP instead it will just use the master socket for sending.</p> </dd> 
<dt>master</dt> 
<dd>This will just return the FD for the master socket. This is used by <b>Leg</b> in case the <b>SocketPool</b> was created outside the <b>Leg</b>.</dd> 
<dt>attach_eventloop(LOOP, CALLBACK)</dt> 
<dd>This attaches the <b>SocketPool</b> to a Net::SIP::Dispatcher::EventLoop object so that it can be used for event based I/O. This attaches <b>CALLBACK</b> as read handler to the given <b>LOOP</b> to handle new packets coming in through the sockets inside the <b>SocketPool</b>. It will accept any callback suitable for <b>invoke_callback</b> and will invoke it with &quot;[PKT, FROM]&quot; where <b>PKT</b> is the freshly read Net::SIP::Packet and <b>FROM</b> the origin of this packet as hash. This hash includes &quot;addr&quot;, &quot;port&quot; of the sender, &quot;family&quot; of the socket, &quot;proto&quot; as the used protocol (i.e. 'udp', 'tcp' or 'tls') and &quot;socket&quot; for the local socket object where the packet was received on. This socket is either an IO::Socket or IO::Socket::SSL object and is only intended for passive use, for example to extract the certificate send by the peer. <p>If <b>LOOP</b> is undef it will just detach from the current loop.</p> <p>This function is used from inside Net::SIP::Dispatcher to attach a legs sockets to the event loop and process incoming data.</p> </dd>
</dl>
<p>Additionally to these methods the internal configuration can be adjusted with &quot;use&quot; or &quot;import&quot;:</p>

<pre>    use Net::SIP::SocketPool (MAX_SIP_HEADER =&gt; 2**14, ... );
</pre>
<p>The following settings are possible this way:</p>
<dl> 
<dt>MAX_SIP_HEADER</dt> 
<dd>maximum size of SIP header, default &quot;2**14&quot;</dd> 
<dt>MAX_SIP_BODY</dt> 
<dd>maximum size of SIP body, default &quot;2**16&quot;</dd> 
<dt>MAX_TIDLIST</dt> 
<dd>This is maximum size of remembered incoming requests per socket. These requests need to be remembered so that outgoing responses can be sent back through the same connection as the request came in. This defaults to 30.</dd> 
<dt>MIN_EXPIRE, MAX_EXPIRE</dt> 
<dd>The minimal time for socket expiration and the maximum time. These default to 15 and 120 (seconds). The exact time for expiration depends on the number of sockets in the socketgroup, i.e. the more sockets the shorter the expiration timeout.</dd> 
<dt>CONNECT_TIMEOUT</dt> 
<dd>The timeout used for establishing a TCP connection. Default to 10 (seconds).</dd> 
<dt>TCP_READSIZE</dt> 
<dd>The amount of data it tries to read within a single sysread, default 2**16.</dd>
</dl>
