---
title: "Net::SIP::Endpoint(3)"
name: "net-sip-endpoint"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-sip-endpoint/"
description: "Net::SIP::Endpoint – Endpoint for SIP packets (UAC,UAS)"
---

<p>Net::SIP::Endpoint – Endpoint for SIP packets (UAC,UAS)</p> <h2>SYNOPSIS</h2>
<pre><code>  my $disp = Net::SIP::Dispatcher-&gt;new(...);
  my $ua = Net::SIP::Endpoint-&gt;new($disp);
  $ua-&gt;register(
        from =&gt; 'sip:me@example.com',
        contact =&gt; 'sip:me@192.168.0.1',
        registrar =&gt; 'sip:192.168.0.10:5060'
  );</code></pre><h2>DESCRIPTION</h2>
<p>The package implements a communication endpoint for SIP. This is usually a phone, but can also be a stateful proxy (because it retransmits packets itself).</p>
<p>It provides methods to send arbitrary requests but also for sending special requests like INVITE or REGISTER. Together with Net::SIP::Endpoint::Context it implements the behavior of the endpoint.</p>
<p>For incoming requests the endpoint usually communicates with the upper layer, the application, which is the interface to the user (e.g. let it ring for incoming calls, create response for call accepted if user picks up phone on incoming call etc).</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new ( DISPATCHER )</dt> 
<dd>Creates a new endpoint and sets it as the receiver for incoming packets at the Net::SIP::Dispatcher DISPATCHER. The endpoint will use DISPATCHER for outgoing packets and will receive incoming packets from it.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>set_application ( APP )</dt> 
<dd>Sets APP as the upper layer, e.g. the layer between the user and the endpoint object $self. APP is either an object which has a method <b>receive</b> or a callback usable by <b>invoke_callback</b> in Net::SIP::Util. <p>The callback will be invoked with the following arguments:</p> </dd>
</dl> <dl> 
<dt>ENDPOINT</dt> 
<dd>This is the endpoint itself, e.g. $self.</dd> 
<dt>CTX</dt> 
<dd>The Net::SIP::Endpoint::Context object for the current call.</dd> 
<dt>REQUEST</dt> 
<dd>The Net::SIP::Request which caused the invocation of the call, e.g. an INVITE on new calls, ACK if the peer established the call, BYE if a call gets closed by the peer etc.</dd> 
<dt>LEG</dt> 
<dd>The Net::SIP::Leg object where the call came in. Together with FROM used to send response packet back to peer.</dd> 
<dt>FROM</dt> 
<dd>Hash with information about the sender of the request (keys &quot;proto&quot;, &quot;addr&quot;, &quot;host&quot;, &quot;port&quot; and &quot;family&quot;)</dd>
</dl> <p>It will call into APP in various incoming requests, like:</p>
<dl> 
<dt>INVITE</dt> 
<dd>In this case APP should ring the user and while ringing send &quot;180 Ringing&quot; responses back to the peer, using &quot;ENDPOINT-&gt;new_response&quot;. After some time it should send a final response (like &quot;200 Ok&quot; if the user accepted the call).</dd> 
<dt>ACK</dt> 
<dd>This is the sign, that the peer established the call. APP should now expect to process incoming RTP data and send RTP data itself.</dd> 
<dt>CANCEL, BYE</dt> 
<dd>This informs APP, that the call is closed. No need for the APP to send a response itself, this was already handled by the endpoint (because there is no choice of responses, it can hardly not accept a BYE).</dd> 
<dt>other requests</dt> 
<dd>Like OPTION,.. . Theseneed to be fully handled by APP, e.g. send the appropriate response back using &quot;ENDPOINT-&gt;new_response&quot;.</dd>
</dl> 
<dl> 
<dt>invite ( CTX, [ CALLBACK, BODY, %ARGS ] )</dt> 
<dd>Creates a new INVITE request and delivers it to the peer. Simply calls <b>new_request</b> with the method 'INVITE'. See this method for information for the arguments.</dd> 
<dt>register ( %ARGS )</dt> 
<dd>Registers endpoint at remote registrar. %ARGS needs to be filled as follows:</dd>
</dl> <dl> 
<dt>registrar</dt> 
<dd>SIP URI of registrar, i.e. anything acceptable to <b>sip_uri2parts</b> from Net::SIP::Util. Mandatory.</dd> 
<dt>from</dt> 
<dd>The address to register at the registrar. Mandatory.</dd> 
<dt>contact</dt> 
<dd>The contact, under which &quot;from&quot; will be registered. Mandatory.</dd> 
<dt>auth</dt> 
<dd>Authorization info, see method <b>authorize</b> in Net::SIP::Request for information about the format. Optional.</dd> 
<dt>expires</dt> 
<dd>Expires time. Optional, defaults to 900.</dd> 
<dt>callback</dt> 
<dd>Optional callback, e.g. called if requests come in from the peer on the call created for the registration. See <b>invoke_callback</b> in Net::SIP::Util for the format.</dd>
</dl> <p>All other keys will be used as header keys in generating the Net::SIP::Request object.</p> <dl> 
<dt>new_request ( METHOD, CTX, [ CALLBACK, BODY, %ARGS ] )</dt> 
<dd>Method is the uppercase name of the method for which a request should be generated. It can also be already a Net::SIP::Request object in which case no new request object will be generated, but the provided delivered. <p>CTX is either an existing Net::SIP::Endpoint::Context object or a hash reference which will be used to construct one. It contains information about &quot;from&quot; and &quot;to&quot; etc. See constructor in Net::SIP::Endpoint::Context for details. In case of a hash reference <b>auth</b> and <b>callid</b> from ARGS will be used for the newly constructed context.</p> <p>If it is an existing CTX it has to be one which is already managed by this endpoint (e.g. one returned by this method), the endpoint will only manage CTX which it created itself so that a context cannot be shared between multiple endpoints.</p> <p>CALLBACK is a callback usable by <b>invoke_callback</b> in Net::SIP::Util. If defined it will be set up as the new default callback for the context.</p> <p>BODY is a string or an object for the SIP body accepted by the constructor of Net::SIP::Request. See there.</p> <p>If a response object is given as <b>resp40x</b> in ARGS it will be used to authorize the newly created request.</p> <p>Anything else in %ARGS will be used to construct the SIP header. See constructor in Net::SIP::Request.</p> <p>It returns the Net::SIP::Endpoint::Context object for this request which can be then used for further requests in the same call.</p> </dd> 
<dt>cancel_invite ( CTX, REQUEST, CALLBACK )</dt> 
<dd>Cancel the given request within the given context (e.g send CANCEL request). If no REQUEST is given it will cancel the most recent INVITE. Returns the number of requests canceled, e.g. 0 or 1. <p>CALLBACK will be used as the callback for the CANCEL request it sends using <b>new_request</b>.</p> </dd> 
<dt>close_context ( CTX )</dt> 
<dd>Delete Net::SIP::Endpoint::Context object CTX from the list of active calls.</dd> 
<dt>receive ( PACKET, LEG, FROM )</dt> 
<dd>Called from dispatcher on incoming packets. <p>PACKET is the incoming Net::SIP::Packet, LEG the Net::SIP::Leg where the packet came in and FROM the hash with the sender info.</p> <p>Just forwards to <b>receive_request</b> or <b>receive_response</b> based on the type of packet.</p> </dd> 
<dt>receive_response ( RESPONSE, LEG, FROM )</dt> 
<dd>Handles incoming response packets. Tries to find an active call based on the &quot;Call-Id&quot; header in the packet. If none was found it will drop the packet, otherwise call <b>handle_response</b> on the call context object (Net::SIP::Endpoint::Context).</dd> 
<dt>receive_request ( REQUEST, LEG, FROM )</dt> 
<dd>Handles incoming requests. <p>If there is already a call context for this <b>Call-Id</b> in the request it will use it, otherwise it will create a Net::SIP::Endpoint::Context object based on the information in the request (&quot;from&quot;, &quot;to&quot;, &quot;contact&quot;,... ).</p> <p>Calls <b>handle_request</b> on the existing/new context object.</p> </dd> 
<dt>new_response ( CTX, RESPONSE, LEG, ADDR )</dt> 
<dd>Delivers Net::SIP::Response packet RESPONSE through the endpoints dispatcher to ADDR (hash) using Net::SIP::Leg LEG. LEG and ADDR are usually the leg and the senders address where the associated request came in. <p>CTX is the context from the call, where the associated request came in.</p> <p>If the response is a 2xx response to a INVITE and no &quot;contact&quot; header is given as required from the RFC it will add one based on the CTX.</p> </dd>
</dl>
