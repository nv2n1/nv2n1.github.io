---
title: "Net::SIP::Endpoint::Context(3)"
name: "net-sip-endpoint-context"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-sip-endpoint-context/"
description: "Net::SIP::Endpoint::Context – Call context for endpoint"
---

<p>Net::SIP::Endpoint::Context – Call context for endpoint</p> <h2>SYNOPSIS</h2>
<pre><code>  my $ctx = Net::SIP::Endpoint::Context-&gt;new( to =&gt; .., from =&gt; .. );
  my $request = $ctx-&gt;new_request(..);</code></pre><h2>DESCRIPTION</h2>
<p>This package manages the call context (from,to,call-id, recorded routes..) for a call to an Net::SIP::Endpoint. It maintains the state of the current call (local and remote cseq, current state within INVITE transaction) and handles requests and responses according to this state.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new ( ARGS )</dt> 
<dd>ARGS is either a hash reference or a hash. It contains the following mandatory keys:</dd>
</dl> <dl> 
<dt>from</dt> 
<dd>Initiator of call. This is the local address for outgoing calls and the peers address for incoming calls.</dd> 
<dt>to</dt> 
<dd>Target of call.</dd>
</dl> <p>And the following optional keys:</p>
<dl> 
<dt>contact</dt> 
<dd>Contact info for context.</dd> 
<dt>incoming</dt> 
<dd>Flag, if the context resulted from an incoming call.</dd> 
<dt>auth</dt> 
<dd>Authorization info, used if outgoing requests need authorization. See method <b>authorize</b> in Net::SIP::Request for information on the format.</dd> 
<dt>route</dt> 
<dd>\@List of predefined routes (which will be used to create <b>Route</b> SIP header in requests).</dd> 
<dt>via</dt> 
<dd>\@List of predefined <b>Via</b> values used in locally generated responses. This is usually set if the context was created by an incoming request from the <b>Via</b> header in the request.</dd> 
<dt>callid</dt> 
<dd>Value of <b>Call-Id</b> header. If not given it will be generated. It's usually given for incoming calls, but not for outgoing calls.</dd> 
<dt>cseq</dt> 
<dd>Initial local sequence number for the <b>CSeq</b> SIP header. Defaults to 0, e.g. the first request will get the sequence number 1.</dd>
</dl>  <h2>METHODS</h2>
<dl> 
<dt>callid</dt> 
<dd>Returns callid of current call.</dd> 
<dt>peer</dt> 
<dd>Returns peer of call. For incoming calls this is the sender, for outgoing calls the recipient of the call.</dd> 
<dt>new_request ( METHOD, [ BODY, %ARGS ] )</dt> 
<dd>Creates a new requests for method METHOD with body BODY and additional SIP headers defined by %ARGS. The headers for &quot;to&quot;, &quot;from&quot;, &quot;contact&quot;, &quot;route&quot; will be created from the call context info in $self. <p>One special ARGS can be <b>resp40x</b> which should point to a 401/407 SIP response containing the offer from the server for authorization. This way authorization can be fully controlled, e.g. first trying w/o authorization and then retrying with authorization credentials and the 40x response.</p> <p>METHOD might be already a Net::SIP::Request object in which case it will be used unmodified. BODY might be a string or object (see constructor of Net::SIP::Request).</p> <p>It will add the request to the list of active transactions within the context $self, e.g. will be prepared to get responses for it. The callback for the transaction is copied from the default callback for the context, so that it stays the same, even if the default callback changes.</p> <p>It returns the created request object.</p> </dd> 
<dt>find_outstanding_requests ( %FILTER )</dt> 
<dd>Returns list of outstanding requests (e.g INVITE w/o reply) for this context. Returns a list of outstanding request (Net::SIP::Request objects) with the most recent requests first. <p>FILTER might be used to restrict the search. With key <b>request</b> a Net::SIP::Request object is expected and it will restrict the search to this object (e.g. it will return the object if it is outstanding). With key <b>method</b> a method can be specified and only requests with this method will be returned.</p> </dd> 
<dt>set_callback ( CALLBACK )</dt> 
<dd>Sets callback for context, which will be used if the upper layer need to be notified, e.g on incoming requests or an permanent delivery errors. CALLBACK is a callback usable by <b>invoke_callback</b> in Net::SIP::Util and will be invoked with the following arguments (some arguments make only sense for incoming packets).</dd>
</dl> <dl> 
<dt>CTX</dt> 
<dd>The call context, e.g. $self.</dd> 
<dt>ENDPOINT</dt> 
<dd>The Net::SIP::Endpoint object managing CTX.</dd> 
<dt>ERROR</dt> 
<dd>The errno of the error occurred ( undef or 0 if no error ). These are the same numbers defined in Errno, but they are usually not set by a system call, but by the dispatcher (like ETIMEDOUT if delivery failed permanently after none of the retransmits succeeded or EHOSTUNREACH if it cannot resolve the SIP URI).</dd> 
<dt>CODE</dt> 
<dd>This is the response CODE from an incoming response packet. Undef if the incoming packet was no response.</dd> 
<dt>PACKET</dt> 
<dd>This is the packet which caused the callback. Only for incoming packets.</dd> 
<dt>LEG</dt> 
<dd>Net::SIP::Leg where the packet came in.</dd> 
<dt>FROM</dt> 
<dd>&quot;ip:port&quot; of sender of incoming packet.</dd>
</dl> 
<dl> 
<dt>request_delivery_done ( ENDPOINT, TID, ERROR )</dt> 
<dd>Callback setup at delivery of the packet and called with ERROR FALSE if the packet was delivered successfully over a reliable transport or with ERROR an errno if the packet could not be delivered (or no reply came in for packet, so one can assume that the recipient did not get it). <p>For details on ERROR see <b>set_callback</b>.</p> <p>TID is the transaction ID, see method <b>tid</b> in Net::SIP::Packet. ENDPOINT is the endpoint managing the context $self.</p> </dd> 
<dt>handle_response ( RESPONSE,LEG,FROM,ENDPOINT )</dt> 
<dd>Called from the endpoints <b>receive_response</b> method it handles responses to requests originated from the context $self. <p>RESPONSE is the response packet, LEG the leg where the packet came in and FROM the &quot;ip:port&quot; of the sender. ENDPOINT is the endpoint managing the context $self.</p> <p>First it checks if the response matches an active transaction (which begun its life in <b>new_request</b>) and if not it drops the response.</p> <p>Then it checks if the response came in to the right leg, e.g. if the <b>Via</b> header of the packet matches the <b>Via</b> header the leg creates. If not the packet will be dropped.</p> <p>Then it checks if the method in the <b>CSeq</b> header of the response matches the expected method in the transaction (for INVITEs this could be either INVITE or ACK, depending on the state of the transaction). If it not matches the packet will be dropped. (All of these packet drops could be observed if you enable debugging, see Net::SIP::Debug.</p> <p>If the response is for a BYE or CANCEL request the call will be closed.</p> <p>If the response is the unsuccessful final response for an INVITE an ACK will be send, if it's preliminary response it will invoke the callback for the transaction.</p> <p>If the response is a successful final response for an INVITE it will save the routes from the <b>Record-Route</b> header for future requests and create an ACK request. The transaction callback will be invoked and gets as an additional argument the created ACK request, which then can be modified by the callback. The callback should not send the ACK request by itself, it should just modify the given request and sending will be done after the callback returned.</p> <p>If the response is a successful final response to a request other then INVITE it will invoke callback which should fully handle the response.</p> <p>If the response code is 401 (Unauthorized) or 407 (Proxy Authentication Required) and if the context has authorization info (key <b>auth</b> in the constructor)) it will try to authorize the request based on the realms given in the response and if it can find authorization info for at least parts of the required realms it will redeliver the request. Otherwise it will invoke the callback with an error of EPERM.</p> <p>If the response code is 300 (Multiple Choices) or 301 (moved permanently) it will invoke the callback because it cannot resolve the issue automatically. But if it's 302 (Moved Temporarily) it will rewrite the request based on the <b>Contact</b> header in the response and redeliver it automatically.</p> <p>If the response is 305 (Use Proxy) it will take the information from <b>Contact</b> as the upstream proxy and insert it into the routes, so that it will use it as the next hop. Then it rewrites the request for the new routes and redelivers it.</p> <p>For all other responses the callback will be invoked, e.g the issue has to be resolved by the users application.</p> </dd> 
<dt>handle_request ( REQUEST,LEG,FROM,ENDPOINT )</dt> 
<dd>Called from the endpoints <b>receive_request</b> method it handles incoming requests for call context $self. <p>REQUEST is the request packet, LEG the leg where the packet came in and FROM the &quot;ip:port&quot; of the sender. ENDPOINT is the endpoint managing the context $self.</p> <p>First it checks if the sequence number of the incoming request (<b>CSeq</b> header) is not lower then the sequence number of the last request received. Otherwise it will drop the request.</p> <p>The it checks if the sequence number is the same as for the last request. If it is higher it must be a new request, otherwise it is a retransmit or an ACK or CANCEL to an INVITE request. If it's a retransmit it will be dropped.</p> <p>If the incoming request is an INVITE it will automatically deliver a response &quot;100 Trying&quot; and then invoke the callback, so that the application might issue &quot;180 Ringing&quot; responses and finally a final response, like &quot;200 Ok&quot;.</p> <p>If the incoming request is CANCEL or BYE it will issue a response &quot;200 Closing&quot; and close the context.</p> <p>All other requests must be handled by the application, e.g. the callback will be invoked.</p> </dd>
</dl>
