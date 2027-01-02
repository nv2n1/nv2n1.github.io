---
title: "Net::SIP::Leg(3)"
name: "net-sip-leg"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-sip-leg/"
description: "Net::SIP::Leg – Wrapper around Socket for sending and receiving SIP packets"
---

<p>Net::SIP::Leg – Wrapper around Socket for sending and receiving SIP packets</p> <h2>SYNOPSIS</h2>
<pre><code>  my $leg = Net::SIP::Leg-&gt;new( addr =&gt; '192.168.0.2' );
  $leg-&gt;deliver( $packet, '192.168.0.5:5060' );</code></pre><h2>DESCRIPTION</h2>
<p>A <b>Leg</b> wraps the socket which is used to send and receive packets. It provides ways to strip <b>Via</b> header from incoming packets, to add <b>Via</b> header to outgoing packets and to add <b>Record-Route</b> header while forwarding.</p>
<p>It's usually not used directly, but from Net::SIP::Dispatcher.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new ( %ARGS )</dt> 
<dd>The constructor creates a new object based on the hash %ARGS. The following keys are used from %ARGS:</dd>
</dl> <dl> 
<dt>sock</dt> 
<dd>The socket as IO::Socket object. &quot;addr&quot;, &quot;port&quot;, &quot;family&quot; and &quot;proto&quot; will be determined from this object and not from %ARGS. This will be used to create the <b>SocketPool</b> object.</dd> 
<dt>socketpool</dt> 
<dd>The socketpool as Net::SIP::SocketPool compatible object. This argument can not be used together with &quot;sock&quot;. It will instead determine the master socket by calling <b>master</b> on the given <b>SocketPool</b> object.</dd> 
<dt>addr</dt> 
<dd>The local IP address of the socket. If this is given but no port it will extract port from addr, if it's in the format &quot;host:port&quot;.</dd> 
<dt>host</dt> 
<dd>The hostname matching &quot;addr&quot;. This is used to create default contact information and the Via header. If not given defaults to the IP address. Use of hostname instead of IP address is relevant for TLS where the name is needed in validation of the peers certificate.</dd> 
<dt>port</dt> 
<dd>The port of the socket. Defaults to 5060.</dd> 
<dt>family</dt> 
<dd>The family of the socket. Will be determined from &quot;addr&quot; if omitted.</dd> 
<dt>proto</dt> 
<dd>The connection protocol, e.g. 'udp', 'tcp' or 'tls'. Defaults to 'udp'.</dd> 
<dt>dst</dt> 
<dd>The optional fixed target of the leg as hash with keys &quot;host&quot;, &quot;addr&quot;, &quot;port&quot; and &quot;family&quot;.</dd> 
<dt>contact</dt> 
<dd>Optional contact information which will be added as <b>Record-route</b> header to outgoing requests and used within Contact header for 200 Responses to INVITE. If not given it will be created based on &quot;addr&quot;, &quot;port&quot; and &quot;proto&quot;.</dd> 
<dt>tls</dt> 
<dd>Optional arguments to be used in creating a TLS connection, as expected by IO::Socket::SSL. These are used for both incoming and outgoing TLS connection. Typically this involves &quot;SSL_cert_file&quot;, &quot;SSL_key_file&quot; and &quot;SSL_ca_file&quot; or similar.</dd>
</dl> <p>If no socket is given with &quot;sock&quot; it will be created based on &quot;addr&quot;, &quot;port&quot; and &quot;proto&quot;. If this fails the constructur will die().</p>
<p>The constructor will create a uniq branch tag for this leg.</p> <h2>METHODS</h2>
<dl> 
<dt>forward_incoming ( PACKET )</dt> 
<dd>Modifies the Net::SIP::Packet PACKET in-place for forwarding, e.g strips top <b>Via</b> header in responses, adds <b>received</b> parameter to top <b>Via</b> header in requests, handles the difference between forwarding of requests to strict or loose routes and inserts <b>Record-Route</b> header in requests.</dd> 
<dt>forward_outgoing ( PACKET, LEG_IN )</dt> 
<dd>Similar to <b>forward_incoming</b>, but will be called on the outgoing leg. LEG_IN is the Net::SIP::Leg, where the packet came in (and where <b>forward_incoming</b> was called). Will add <b>Record-Route</b> header and remove itself from <b>Route</b>.</dd> 
<dt>deliver ( PACKET, ADDR, [ CALLBACK ] )</dt> 
<dd>Delivers Net::SIP::Packet PACKET through the leg $self to ADDR. ADDR is a hash with the keys &quot;host&quot;, &quot;addr&quot;, &quot;port&quot; and &quot;family&quot;. Usually this method will be call from within Net::SIP::Dispatcher. <p>If the packet was received by the other end (which is only possible to say if a reliable protocol, e.g. 'tcp' was used) it will call CALLBACK if provided. See <b>invoke_callback</b> in Net::SIP::Util for the format of callbacks. If the packet could not be delivered CALLBACK will be invoked with the appropriate errno ($!).</p> <p>While delivering requests it adds a <b>Via</b> header.</p> </dd> 
<dt>receive(PACKET, FROM)</dt> 
<dd>This is called from the dispatcher if the the Net::SIP::Packet <b>PACKET</b> was received from <b>FROM</b>. FROM is given as hash with keys &quot;addr&quot;, &quot;port&quot;, &quot;family&quot; and &quot;proto&quot;. This function might process the packet further or block it. <p>It will return &quot;(PACKET, FROM)&quot; in the normal case or &quot;()&quot; if blocked.</p> </dd> 
<dt>check_via ( PACKET )</dt> 
<dd>Returns TRUE if the top <b>Via</b> header in the Net::SIP::Packet PACKET contains the <b>branch</b>-tag from $self, otherwise FALSE. Used to check if the response came in through the same leg the response was send.</dd> 
<dt>add_via ( PACKET )</dt> 
<dd>Adds itself to PACKET as <b>Via</b> header.</dd> 
<dt>can_deliver_to ( ADDR|%SPEC )</dt> 
<dd>Returns TRUE if the leg can deliver address specified by ADDR or %SPEC. ADDR is a full or partial SIP URI. <p>If the caller has 'proto','addr','port' and 'family' already as separate items it can call the method with %SPEC instead.</p> <p>Right now it has now way to check if the leg can deliver to a specific host because it has no access to the routing information of the underlying OS, so that only proto will be checked.</p> </dd> 
<dt>match(%SPEC)</dt> 
<dd>This checks if the given <b>SPEC</b> matches the leg. This is used from inside the <b>get_legs</b> in Net::SIP::Dispatcher to get all legs matching specific criteria. The <b>SPEC</b> can contain the keys &quot;addr&quot;, &quot;port&quot; and &quot;proto&quot; which match the arguments given during construction of the leg or are obtained from the legs socket. Additionally &quot;sub&quot; can be used to specify a function which gets called with the leg object and must return true on match only. <p>The method returns true if there was a full match and false otherwise.</p> </dd> 
<dt>socketpool</dt> 
<dd>This returns the Net::SIP::SocketPool object associated with the leg.</dd> 
<dt>laddr(LEVEL)</dt> 
<dd>This will return the local address of the socket, either as address only (<b>LEVEL</b> is 0) or as &quot;ip:port&quot; (higher levels).</dd> 
<dt>dump</dt> 
<dd>Returns string containing information about the leg. Used for debugging.</dd>
</dl>
