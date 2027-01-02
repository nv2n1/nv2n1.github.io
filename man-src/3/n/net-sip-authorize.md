---
title: "Net::SIP::Authorize(3)"
name: "net-sip-authorize"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-sip-authorize/"
description: "Net::SIP::Authorize – enforce authorization of packets"
---

<p>Net::SIP::Authorize – enforce authorization of packets</p> <h2>SYNOPSIS</h2>
<pre><code>  my $auth = Net::SIP::Authorize-&gt;new(
        dispatcher =&gt; $dispatcher,
        realm      =&gt; 'net-sip.example.com',
        user2pass  =&gt; \&amp;give_pass_for_user,
        i_am_proxy =&gt; 1,
  );
  my $proxy = Net::SIP::StatelessProxy-&gt;new...
  my $chain = Net::SIP::ReceiveChain-&gt;new(
        # all requests for proxy need to be authorized
        [ $auth,$proxy ]
  );</code></pre><h2>DESCRIPTION</h2>
<p>This package is used inside a Net::SIP::ReceiveChain to make sure, that requests are authorized before they get handled by the next receiver in the chain.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new ( %ARGS )</dt> 
<dd>This creates a new registar object, %ARGS can have the following keys:</dd>
</dl> <dl> 
<dt>dispatcher</dt> 
<dd>Net::SIP::Dispatcher object manging the registar. Mandatory.</dd> 
<dt>realm</dt> 
<dd>The realm for the authentication request. Defaults to 'p5-net-sip'.</dd> 
<dt>opaque</dt> 
<dd>Optional value for &quot;opaque&quot; parameter for the authentication request. If none is given no &quot;opaque&quot; parameter will be used.</dd> 
<dt>user2a1</dt> 
<dd>Either hash reference with &quot;user,a1_hex&quot; mapping or callback, which gives &quot;a1_hex&quot; if called with &quot;user,realm&quot;. For the meaning of &quot;a1_hex&quot; see RFC 2617.</dd> 
<dt>user2pass</dt> 
<dd>Either hash reference with &quot;user,password&quot; mapping or callback, which gives &quot;password&quot; if called with &quot;user&quot;. This parameter will only be used if &quot;user2a1&quot; does not result in a defined &quot;a1_hex&quot; for &quot;user&quot;.</dd> 
<dt>i_am_proxy</dt> 
<dd>Flag if the object behind works as a proxy (e.g. Net::SIP::StatelessProxy) and sends &quot;Proxy-Authenticate&quot; or if it is an endpoint (e.g. Net::SIP::Endpoint, Net::SIP::Registrar) which sends &quot;WWW-Authenticate&quot;.</dd> 
<dt>filter</dt> 
<dd>Additional filter for authorization, e.g. if authorization based on username and passwort succeeded it might still fail because of these filters. Filter is a hash with the method as key. <p>The value can be an additional authorization (in which case it must succeed), a list of authorizations (all of them must succeed), or a list with a list of authorizations (at least one of the inner lists must succeed).</p> <p>The additional authorization can be a name of a Net::SIP::Authorize subclass (e.g. &quot;ToIsFrom&quot; means &quot;Net::SIP::Authorize::ToIsFrom&quot;) which has a &quot;verify&quot; function or a &quot;[\&amp;callback]&quot;.</p> <p>The verify function or callback will be called with &quot;($packet,$leg,$addr,$auth_user,$auth_realm)&quot; where $packet is the request, $leg the Net::SIP::Leg object where the packet came in, $addr the senders address, $auth_user the username from the authorized user and $auth_realm the realm which was used for authorization. Success for verification means that the function must return true.</p> <p>The following authorization subclasses are defined:</p> </dd>
</dl> <dl> 
<dt>FromIsRealm</dt> 
<dd>Succeeds if the senders domain is the realm or a subdomain of the realm.</dd> 
<dt>FromIsAuthUser</dt> 
<dd>Succeeds if the username of the sender equals the username used for authorization.</dd> 
<dt>ToIsFrom</dt> 
<dd>Succeeds if To header equals From header. This can be used to make sure, that a user can only call REGISTER for itself.</dd>
</dl> <p>Example:</p>

<pre>  filter =&gt; {
    REGISTER =&gt; [
      # all of these must succeed
      [ 'ToIsFrom','FromIsRealm','FromIsAuthUser' ],
      # or this
      [ \&amp;callback ],
    ],
    INVITE =&gt; 'FromIsRealm',
  }
</pre>  <h2>METHODS</h2>
<dl> 
<dt>receive ( PACKET,LEG,FROM )</dt> 
<dd>PACKET is the incoming packet, LEG is the Net::SIP::Leg where the packet arrived and FROM is the &quot;ip:port&quot; of the sender. Responses will be send back to the sender through the same leg. <p>Called from the managing Net::SIP::Dispatcher object if a new packet arrives.</p> <p>Returns TRUE if the packet was fully handled by this object which is the case, if the packet was not authorized so that a 401 or 407 (if &quot;i_am_proxy&quot;) response was send back.</p> <p>Returns FALSE if packet was authorized and should be handled be the next object in the Net::SIP::ReceiveChain. In this case it usually changes the packet to remove the local authorization information.</p> </dd>
</dl>
