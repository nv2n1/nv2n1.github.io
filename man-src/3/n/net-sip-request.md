---
title: "Net::SIP::Request(3)"
name: "net-sip-request"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-sip-request/"
description: "Net::SIP::Request – handling of SIP request packets"
---

<p>Net::SIP::Request – handling of SIP request packets</p> <h2>SYNOPSIS</h2>
<pre><code>  my $req = Net::SIP::Request-&gt;new( 'INVITE',... );
  my $ack = $req-&gt;create_ack();</code></pre><h2>DESCRIPTION</h2>
<p>Subclass of Net::SIP::Packet for handling request packets. Has methods to create responses to requests and to authorize requests.</p> <h2>EXAMPLES</h2>
<pre>  # create INVITE request
  my $invite = Net::SIP::Request-&gt;new(
        'INVITE', 'sip:you@example.com',
        { from =&gt; ..., to =&gt; ... },
        Net::SIP::SDP-&gt;new( ... )
  );
  # somehow send request and retrieve response $resp
  ...
  if ( $resp-&gt;code eq '401' or $resp-&gt;code eq '407' ) {
        # need to authorize request
        $invite-&gt;authorize( $resp, [ username, password ] );
        # somehow send again and retrieve response $resp
        ...
  }
  if ( $resp-&gt;code ~m{^[2345]\d\d} ) {
        # got final response, send ACK
        my $ack = $invite-&gt;create_ack( $resp );
        # somehow send $ack
        ...
  }
</pre> <h2>CONSTRUCTOR</h2>
<p>Inherited from Net::SIP::Packet. See there.</p> <h2>METHODS</h2>
<dl> 
<dt>method</dt> 
<dd>Get method of request.</dd> 
<dt>uri</dt> 
<dd>Get URI part of request.</dd> 
<dt>set_uri ( STRING )</dt> 
<dd>Set URI of request to STRING</dd> 
<dt>set_cseq ( NUMBER )</dt> 
<dd>Set sequence number if &quot;CSeq&quot; header to NUMBER.</dd> 
<dt>create_ack ( RESPONSE )</dt> 
<dd>Returns Net::SIP::Request object for ACK request for the case when Net::SIP::Response RESPONSE was received in reply for packet $self.</dd> 
<dt>create_cancel</dt> 
<dd>Returns Net::SIP::Request object to cancel request in $self.</dd> 
<dt>create_response ( CODE, [MSG,] [ \%HEADER, BODY ] )</dt> 
<dd>Returns Net::SIP::Response packet for the received request $self with numerical code CODE and text message MSG. Header for the response will be based on the request, but can be added or overridden using \%HEADER. If MSG is not given (e.g. argument is missing, second argument is \%HEADER already) a builtin message for the code will be used. <p>For details to \%HEADER and BODY see <b>new_from_parts</b> in Net::SIP::Packet.</p> </dd> 
<dt>authorize ( RESPONSE, AUTH )</dt> 
<dd>Tries to authorize request $self based on the information in RESPONSE (a 401 or 407 &quot;Authorization required&quot; response) and AUTH. AUTH is either &quot;[ user,pass ]&quot; if a global authorization info exists for all realms or &quot;{ realm1 =&gt; [ user1,pass1 ], realm2 =&gt; [ user2,pass2 ],... }&quot; if different credentials are provided for different realms or a callback &quot;callback(realm)-&gt;[user,pass]&quot;. The realms, for which authorization is needed, are read from RESPONSE. <p>The request $self is modified in-place. If a modification occurred, e.g. if (parts of) the authorization requests could be resolved it will return TRUE, else FALSE.</p> <p>Supports only RFC2617 with md5 and empty qop or qop 'auth', not md5-sess or qop's like 'auth-int'.</p> </dd>
</dl>
