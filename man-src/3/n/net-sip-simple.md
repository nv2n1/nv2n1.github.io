---
title: "Net::SIP::Simple(3)"
name: "net-sip-simple"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-sip-simple/"
description: "Net::SIP::Simple – Simple interface for using Net::SIP"
---

<p>Net::SIP::Simple – Simple interface for using Net::SIP</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::SIP;
  # create new agent
  my $ua = Net::SIP::Simple-&gt;new(
        outgoing_proxy =&gt; '192.168.0.10',
        registrar =&gt; '192.168.0.10',
        domain =&gt; 'example.com',
        from =&gt; 'me',
        auth =&gt; [ 'me','secret' ],
  );
  # Register agent
  $ua-&gt;register;
  # Invite other party, send announcement once connected
  my $call = $ua-&gt;invite( 'you',
        init_media =&gt; $ua-&gt;rtp( 'send_recv', 'announcement.pcmu-8000' ),
        asymetric_rtp =&gt; 1,
  );
  # Mainloop
  $ua-&gt;loop;</code></pre><h2>DESCRIPTION</h2>
<p>This package implements a simple layer on top of Net::SIP::Endpoint, Net::SIP::Registrar and Net::SIP::StatelessProxy. With the help of this package it is possible to write simple SIP applications with a few lines perl code.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new ( %ARGS )</dt> 
<dd>Creates new Net::SIP::Simple object. <p>It will return the new object for further operations, but the object itself will contain back references to itself in the form of callbacks into the eventloop and dispatcher. This means that that object will not self-destroy, but you need to call <b>cleanup</b> if you want it to go away.</p> <p>%ARGS can be:</p> </dd>
</dl> <dl> 
<dt>outgoing_proxy|proxy</dt> 
<dd>&quot;ip:port&quot; of outgoing proxy. The necessary Net::SIP::Leg to the proxy will be created if no leg exists.</dd> 
<dt>registrar</dt> 
<dd>&quot;ip:port&quot; of registrar. Used in method <b>register</b> if there is no other registrar given.</dd> 
<dt>legs|leg</dt> 
<dd>\@List of legs or single leg. Leg can be an existing Net::SIP::Leg (or derived) object, an IO::Handle (existing socket), a hash reference which can be used in the constructor of Net::SIP::Leg or a string of &quot;proto:ip:port&quot;. In the latter case &quot;proto&quot; can be omitted (including the colon) and defaults to 'udp' and &quot;port&quot; can be omitted to (including the colon) defaulting to 5060. <p>Either <b>legs</b> or <b>outgoing_proxy</b> has to be provided, e.g. it needs at least one leg.</p> </dd> 
<dt>auth</dt> 
<dd>Authorization data, see method <b>authorize</b> in Net::SIP::Request for details about the format.</dd> 
<dt>domain</dt> 
<dd>Default domain for not fully qualified SIP addresses in &quot;from&quot; and &quot;to&quot; (method <b>invite</b>).</dd> 
<dt>from</dt> 
<dd>SIP address of local sender, either full SIP address or only part before \@, in which case <b>domain</b> has to be provided.</dd> 
<dt>contact</dt> 
<dd>SIP address of local sender, which should be used in the contact header of REGISTER and INVITE requests. If not given <b>from</b> will be used.</dd> 
<dt>options</dt> 
<dd>This is a hash reference containing headers (header-key,value) for replies to an OPTIONS request. If not or only partly given defaults will be used for the headers <b>Allow</b>, <b>Accept</b>, <b>Accept-Encoding</b>, <b>Accept-Language</b> and <b>Supported</b>.</dd> 
<dt>route</dt> 
<dd>Optional list of SIP routes which will be added to route requests.</dd> 
<dt>loop</dt> 
<dd>Eventloop object for dispatcher, see Net::SIP::Dispatcher::Eventloop. Usually not given, because the loop from the dispatcher will be used, but can be given if no dispatcher was given.</dd> 
<dt>dispatcher</dt> 
<dd>Net::SIP::Dispatcher object. Usually not given and will be created, but sometimes one need to share the same dispatcher between multiple Net::SIP::Simple objects.</dd> 
<dt>domain2proxy|d2p</dt> 
<dd>Hash with mapping between domain and upstream proxy. See same key in the constructor of Net::SIP::Dispatcher for more details.</dd> 
<dt>tls</dt> 
<dd>Common TLS settings for all legs which will be created by this object. See &quot;new&quot; in Net::SIP::Leg for more details.</dd>
</dl>  <h2>METHODS</h2>
<dl> 
<dt>cleanup</dt> 
<dd>Cleans up object, removes legs it added from the dispatcher. The EventLoop will also be reset, but only if it was implicitly created inside this object. Needs to be called if you want to destroy the object, because it will not self-destroy (see <b>new</b>).</dd> 
<dt>error ( ERROR )</dt> 
<dd>Either sets current error (used internally) or returns last error.</dd> 
<dt>loop ( [ TIMEOUT, @STOPVAR ] )</dt> 
<dd>Calls the event loops (key <b>loop</b> in constructor&gt; <b>loop</b> method. TIMEOUT is the timeout for the loop in seconds. If not given it will not stop because of timeout. @STOPVAR is a list of scalar references, will stop the loop if any of these references contains TRUE. See method <b>loop</b> in Net::SIP::Dispatcher::Eventloop for more details. <p>The order of TIMEOUT or the STOPVARs is insignificant, e.g. if it finds a reference it will use it as stopvar, otherwise it's used as timeout.</p> </dd> 
<dt>add_timer ( WHEN, CALLBACK, [ REPEAT ] )</dt> 
<dd>Calls same method from the Net::SIP::Dispatcher object in $self. See there for details on arguments.</dd> 
<dt>rtp ( METHOD,@ARGS )</dt> 
<dd>Calls the method METHOD in Net::SIP::Simple::RTP with arguments @ARGS. Currently only does this and thus works as a shortcut. In the future one might add more ways to find the right method for RTP handling (e.g. plugins or similar).</dd> 
<dt>register ( %ARGS )</dt> 
<dd>Registers the user agent. %ARGS can have the key <b>registrar</b> which has precedence over the same key in the constructor. <b>leg</b> specifies the leg where the register request will be send through. If not given it will pick the right leg. <p>If <b>cb_final</b> is specified it is a callback usable by <b>invoke_callback</b> in Net::SIP::Util which will be called, once the registration is completed (e.g. it succeeded or failed). If no <b>cb_final</b> is specified the method will wait, until the registration is completed and return either the expires time given by the registrar or &quot;()&quot; if registration failed.</p> <p>All other keys, like <b>contact</b>, <b>expires</b>, <b>resp40x</b>, <b>auth</b> will be forwarded to method <b>register</b> in Net::SIP::Endpoint. <b>from</b> and <b>auth</b> will be used from %ARGS or if not in %ARGS from the constructor.</p> </dd> 
<dt>invite ( CTX,%ARGS )</dt> 
<dd>Creates a new call and invites peer. Creates a new Net::SIP::Simple::Call object with context CTX and creates an INVITE request for this call using %ARGS. See <b>reinvite</b> in Net::SIP::Simple::Call for more info on %ARGS. <p>CTX can be address of peer or context hash containing the address.</p> <p>Returns with the newly created Net::SIP::Simple::Call object, which can later be used for reINVITEs or BYE etc.</p> <p>Note that in order to have any callbacks triggered by the invite working one needs to keep the returned caller object.</p> </dd> 
<dt>listen ( %ARGS )</dt> 
<dd>Sets up waiting on all legs in $self for incoming calls, e.g. new INVITE requests. All other incoming packets will be dropped. If a call comes in a new Net::SIP::Simple::Call object will be created using %ARGS. <p>The method does not wait for the calls, its setting only the callback on the legs up. Thus it has to be followed by a call to <b>loop</b>.</p> <p>If %ARGS contain &quot;auth_*&quot; keys an Authorizer will be added before the listener. See Net::SIP::Authorize for the keys, e.g. &quot;auth_user2pass&quot; will be forwarded as &quot;user2pass&quot; etc to the authorizer.</p> <p>Special keys not described in Net::SIP::Simple::Call:</p> <p>The returned object can be used together with other objects within &quot;create_chain&quot;, but it should be used as the last object.</p> </dd>
</dl> <dl> 
<dt>filter</dt> 
<dd>A callback usable by <b>invoke_callback</b> in Net::SIP::Util which gets called with the value of the <b>From</b> header and the Net::SIP::Request object from the incoming request. If the callback returns TRUE the call gets accepted, otherwise not.</dd> 
<dt>cb_create</dt> 
<dd>Callback which will be called on accepting the call. Will be called with &quot;CALL,REQUEST,LEG,FROM&quot; where CALL is the newly created Net::SIP::Simple::Call object, REQUEST the creating Net::SIP::Request packet, LEG the incoming leg and FROM the &quot;ip:port&quot; of the sender. <p>Must return TRUE or the call gets not answered.</p> </dd> 
<dt>cb_established</dt> 
<dd>Callback which will be called, after the call is established, e.g. after receiving the ACK from the peer. Will be invoked with 'OK' and the Net::SIP::Simple::Call object as argument.</dd> 
<dt>cb_cleanup</dt> 
<dd>Callback which will be called when the call gets closed to clean up allocated resources. Will be invoked with the Net::SIP::Simple::Call object as argument.</dd>
</dl> 
<dl> 
<dt>create_auth ( %ARGS )</dt> 
<dd>Sets up authorization. See Net::SIP::Authorize for the meaning of %ARGS. The returned object should be used together with other objects within &quot;create_chain&quot;.</dd> 
<dt>create_registrar ( %ARGS )</dt> 
<dd>Sets up a simple registrar using Net::SIP::Registrar. See there for the meaning of %ARGS. <p>Like with <b>listen</b> you need to <b>loop</b> after calling this method, the method itself will not wait.</p> <p>Like with <b>listen</b> authorization can be added uses &quot;auth_*&quot; keys.</p> </dd> 
<dt>create_stateless_proxy ( %ARGS )</dt> 
<dd>Sets up a simple proxy using Net::SIP::StatelessProxy. See there for the meaning of %ARGS. <p>Like with <b>listen</b> you need to <b>loop</b> after calling this method, the method itself will not wait.</p> <p>Like with <b>listen</b> authorization can be added uses &quot;auth_*&quot; keys.</p> </dd> 
<dt>create_chain ( OBJECTS, %ARGS )</dt> 
<dd>Sets up a chain using Net::SIP::ReceiveChain. See there for the meaning of OBJECT and %ARGS. <p>Like with <b>listen</b> you need to <b>loop</b> after calling this method, the method itself will not wait.</p> </dd>
</dl>
