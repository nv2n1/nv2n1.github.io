---
title: "AnyEvent::XMPP::Connection(3)"
name: "anyevent-xmpp-connection"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-xmpp-connection/"
description: "AnyEvent::XMPP::Connection – XML stream that implements the XMPP RFC 3920."
---

<p>AnyEvent::XMPP::Connection – XML stream that implements the XMPP RFC 3920.</p> <h2>SYNOPSIS</h2>
<pre><code>   use AnyEvent::XMPP::Connection;
   my $con =
      AnyEvent::XMPP::Connection-&gt;new (
         username =&gt; "abc",
         domain =&gt; "jabber.org",
         resource =&gt; "AnyEvent::XMPP"
      );
   $con-&gt;reg_cb (stream_ready =&gt; sub { print "XMPP stream ready!\n" });
   $con-&gt;connect; # will do non-blocking connect</code></pre><h2>DESCRIPTION</h2>
<p>This module represents a XMPP stream as described in RFC 3920. You can issue the basic XMPP XML stanzas with methods like &quot;send_iq&quot;, &quot;send_message&quot; and &quot;send_presence&quot;.</p>
<p>And receive events with the &quot;reg_cb&quot; event framework from the connection.</p>
<p>If you need instant messaging stuff please take a look at &quot;AnyEvent::XMPP::IM::Connection&quot;.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new (%args)</b></dt> 
<dd>Following arguments can be passed in %args:</dd>
</dl> <dl> 
<dt>language =&gt; $tag</dt> 
<dd>This should be the language of the human readable contents that will be transmitted over the stream. The default will be 'en'. <p>Please look in RFC 3066 how $tag should look like.</p> </dd> 
<dt>jid =&gt; $jid</dt> 
<dd>This can be used to set the settings &quot;username&quot;, &quot;domain&quot; (and optionally &quot;resource&quot;) from a $jid.</dd> 
<dt>username =&gt; $username</dt> 
<dd>This is your $username (the userpart in the JID); <p>Note: You have to take care that the stringprep profile for nodes can be applied at: $username. Otherwise the server might signal an error. See AnyEvent::XMPP::Util for utility functions to check this.</p> <p><b>NOTE:</b> This field has no effect if &quot;jid&quot; is given!</p> </dd> 
<dt>domain =&gt; $domain</dt> 
<dd>If you didn't provide a &quot;jid&quot; (see above) you have to set the &quot;username&quot; which you want to connect as (see above) and the $domain to connect to. <p><b>NOTE:</b> This field has no effect if &quot;jid&quot; is given!</p> </dd> 
<dt>resource =&gt; $resource</dt> 
<dd>If this argument is given $resource will be passed as desired resource on resource binding. <p>Note: You have to take care that the stringprep profile for resources can be applied at: $resource. Otherwise the server might signal an error. See AnyEvent::XMPP::Util for utility functions to check this.</p> </dd> 
<dt>host =&gt; $host</dt> 
<dd>This parameter specifies the hostname where we are going to connect to. The default for this is the &quot;domain&quot; of the &quot;jid&quot;. <p><b>NOTE:</b> To disable DNS SRV lookup you need to specify the port <b>number</b> yourself. See &quot;port&quot; below.</p> </dd> 
<dt>use_host_as_sasl_hostname =&gt; $bool</dt> 
<dd>This is a special parameter for people who might want to use GSSAPI SASL mechanism. It will cause the value of the &quot;host&quot; parameter (see above) to be passed to the SASL mechanisms, instead of the &quot;domain&quot; of the JID. <p>This flag is provided until support for XEP 0233 is deployed, which will fix the hostname issue w.r.t. GSSAPI SASL.</p> </dd> 
<dt>port =&gt; $port</dt> 
<dd>This is optional, the default value for $port is 'xmpp-client=5222', which will used as $service argument to &quot;tcp_connect&quot; of AnyEvent::Socket. <b>NOTE:</b> If you specify the port number here (instead of 'xmpp-client=5222'), <b>no</b> DNS SRV lookup will be done when connecting.</dd> 
<dt>connect_timeout =&gt; $timeout</dt> 
<dd>This sets the connection timeout. If the socket connect takes too long a &quot;disconnect&quot; event will be generated with an appropriate error message. If this argument is not given no timeout is installed for the connects.</dd> 
<dt>password =&gt; $password</dt> 
<dd>This is the password for the &quot;username&quot; above.</dd> 
<dt>disable_ssl =&gt; $bool</dt> 
<dd>If $bool is true no SSL will be used.</dd> 
<dt>old_style_ssl =&gt; $bool</dt> 
<dd>If $bool is true the TLS handshake will be initiated when the TCP connection was established. This is useful if you have to connect to an old Jabber server, with old-style SSL connections on port 5223. <p>But that practice has been discouraged in XMPP, and a TLS handshake is done after the XML stream has been established. Only use this option if you know what you are doing.</p> </dd> 
<dt>disable_sasl =&gt; $bool</dt> 
<dd>If $bool is true SASL will NOT be used to authenticate with the server, even if it advertises SASL through stream features. Alternative authentication methods will be used, such as IQ Auth (XEP-0078) if the server offers it.</dd> 
<dt>disable_iq_auth =&gt; $bool</dt> 
<dd>This disables the use of IQ Auth (XEP-0078) for authentication, you might want to exclude it because it's deprecated and insecure. (However, I want to reach a maximum in compatibility with AnyEvent::XMPP so I'm not disabling this by default. <p>See also &quot;disable_old_jabber_authentication&quot; below.</p> </dd> 
<dt>anal_iq_auth =&gt; $bool</dt> 
<dd>This enables the anal iq auth mechanism that will first look in the stream features before trying to start iq authentication. Yes, servers don't always advertise what they can. I only implemented this option for my test suite.</dd> 
<dt>disable_old_jabber_authentication =&gt; $bool</dt> 
<dd>If $bool is a true value, then the <b>VERY</b> old style authentication method with <b>VERY</b> old jabber server won't be used when a &lt;stream&gt; start tag from the server without version attribute is received. <p>The <b>VERY</b> old style authentication method is per default enabled to ensure maximum compatibility with old jabber implementations. The old method works as follows: When a &lt;stream&gt; start tag is received from the server with no 'version' attribute IQ Auth (XEP-0078) will be initiated to authenticate with the server.</p> <p>Please note that the old authentication method will fail if &quot;disable_iq_auth&quot; is true.</p> </dd> 
<dt>stream_version_override =&gt; $version</dt> 
<dd><b>NOTE:</b> Only use if you <b>really</b> know what you are doing! <p>This will override the stream version which is sent in the XMPP stream initiation element. This is currently only used by the tests which set $version to '0.9' for testing IQ authentication with ejabberd.</p> </dd> 
<dt>whitespace_ping_interval =&gt; $interval</dt> 
<dd>This will set the whitespace ping interval (in seconds). The default interval are 60 seconds. You can disable the whitespace ping by setting $interval to 0.</dd>
</dl> 
<dl> 
<dt><b>connect ()</b></dt> 
<dd>Try to connect (non blocking) to the domain and port passed in &quot;new&quot;. <p>The connection is performed non blocking, so this method will just trigger the connection process. The event &quot;connect&quot; will be emitted when the connection was successfully established.</p> <p>If the connection try was not successful a &quot;disconnect&quot; event will be generated with an error message.</p> <p>NOTE: Please note that you can't reconnect a AnyEvent::XMPP::Connection object. You need to recreate it if you want to reconnect.</p> <p>NOTE: The &quot;XML&quot; stream initiation is sent when the connection was successfully connected.</p> </dd> 
<dt><b>is_connected ()</b></dt> 
<dd>Returns true if the connection is still connected and stanzas can be sent.</dd> 
<dt><b>set_default_iq_timeout ($seconds)</b></dt> 
<dd>This sets the default timeout for IQ requests. If the timeout runs out the request will be aborted and the callback called with a AnyEvent::XMPP::Error::IQ object where the &quot;condition&quot; method returns a special value (see also &quot;condition&quot; method of AnyEvent::XMPP::Error::IQ). <p>The default timeout for IQ is 60 seconds.</p> </dd> 
<dt><b>send_iq ($type, </b><b>$create_cb</b><b>, </b><b>$result_cb</b><b>, </b><b>%attrs</b><b>)</b></dt> 
<dd>This method sends an IQ XMPP <b>request</b>. <p>If you want to <b>respond</b> to a IQ request you received via the &quot;iq_set_request_xml&quot;, and &quot;iq_get_request_xml&quot; events you have to use the &quot;reply_iq_result&quot; or &quot;reply_iq_error&quot; methods documented below.</p> <p>Please take a look at the documentation for &quot;send_iq&quot; in AnyEvent::XMPP::Writer about the meaning of $type, $create_cb and %attrs (with the exception of the 'timeout' key of %attrs, see below).</p> <p>$result_cb will be called when a result was received or the timeout reached. The first argument to $result_cb will be a AnyEvent::XMPP::Node instance containing the IQ result stanza contents.</p> <p>If the IQ resulted in a stanza error the second argument to $result_cb will be &quot;undef&quot; (if the error type was not 'continue') and the third argument will be a AnyEvent::XMPP::Error::IQ object.</p> <p>The timeout can be set by &quot;set_default_iq_timeout&quot; or passed separately in the %attrs array as the value for the key &quot;timeout&quot; (timeout in seconds btw.).</p> <p>This method returns the newly generated id for this iq request.</p> </dd> 
<dt><b>next_iq_id</b></dt> 
<dd>This method returns the next IQ id that will be used.</dd> 
<dt><b>reply_iq_result ($req_iq_node, </b><b>$create_cb</b><b>, </b><b>%attrs</b><b>)</b></dt> 
<dd>This method will generate a result reply to the iq request &quot;AnyEvent::XMPP::Node&quot; in $req_iq_node. <p>Please take a look at the documentation for &quot;send_iq&quot; in AnyEvent::XMPP::Writer about the meaning $create_cb and %attrs.</p> <p>Use $create_cb to create the XML for the result.</p> <p>The type for this iq reply is 'result'.</p> <p>The &quot;to&quot; attribute of the reply stanza will be set to the &quot;from&quot; attribute of the $req_iq_node. If $req_iq_node had no &quot;from&quot; node it won't be set. If you want to overwrite the &quot;to&quot; field just pass it via %attrs.</p> </dd> 
<dt><b>reply_iq_error ($req_iq_node, </b><b>$error_type</b><b>, </b><b>$error</b><b>, </b><b>%attrs</b><b>)</b></dt> 
<dd>This method will generate an error reply to the iq request &quot;AnyEvent::XMPP::Node&quot; in $req_iq_node. <p>$error_type is one of 'cancel', 'continue', 'modify', 'auth' and 'wait'. $error is one of the defined error conditions described in &quot;write_error_tag&quot; method of AnyEvent::XMPP::Writer.</p> <p>Please take a look at the documentation for &quot;send_iq&quot; in AnyEvent::XMPP::Writer about the meaning of %attrs.</p> <p>The type for this iq reply is 'error'.</p> <p>The &quot;to&quot; attribute of the reply stanza will be set to the &quot;from&quot; attribute of the $req_iq_node. If $req_iq_node had no &quot;from&quot; node it won't be set. If you want to overwrite the &quot;to&quot; field just pass it via %attrs.</p> </dd> 
<dt><b>authenticate</b></dt> 
<dd>This method should be called after the &quot;stream_pre_authentication&quot; event was emitted to continue authentication of the stream. <p>Usually this method only has to be called when you want to register before you authenticate. See also the documentation of the &quot;stream_pre_authentication&quot; event below.</p> </dd> 
<dt><b>send_presence ($type, </b><b>$create_cb</b><b>, </b><b>%attrs</b><b>)</b></dt> 
<dd>This method sends a presence stanza, for the meanings of $type, $create_cb and %attrs please take a look at the documentation for &quot;send_presence&quot; method of AnyEvent::XMPP::Writer. <p>This methods does attach an id attribute to the presence stanza and will return the id that was used (so you can react on possible replies).</p> </dd> 
<dt><b>send_message ($to, </b><b>$type</b><b>, </b><b>$create_cb</b><b>, </b><b>%attrs</b><b>)</b></dt> 
<dd>This method sends a message stanza, for the meanings of $to, $type, $create_cb and %attrs please take a look at the documentation for &quot;send_message&quot; method of AnyEvent::XMPP::Writer. <p>This methods does attach an id attribute to the message stanza and will return the id that was used (so you can react on possible replies).</p> </dd> 
<dt><b>do_rebind ($resource)</b></dt> 
<dd>In case you got a &quot;bind_error&quot; event and want to retry binding you can call this function to set a new $resource and retry binding. <p>If it fails again you can call this again. Becareful not to end up in a loop!</p> <p>If binding was successful the &quot;stream_ready&quot; event will be generated.</p> </dd> 
<dt><b>jid</b></dt> 
<dd>After the stream has been bound to a resource the JID can be retrieved via this method.</dd> 
<dt><b>features</b></dt> 
<dd>Returns the last received &lt;features&gt; tag in form of an AnyEvent::XMPP::Node object.</dd> 
<dt><b>stream_id</b></dt> 
<dd>This is the ID of this stream that was given us by the server.</dd>
</dl> <h2>EVENTS</h2>
<p>The AnyEvent::XMPP::Connection class is derived from the Object::Event class, and thus inherits the event callback registering system from it. Consult the documentation of Object::Event about more details.</p>
<p>NODE: Every callback gets as it's first argument the AnyEvent::XMPP::Connection object. The further callback arguments are described in the following listing of events.</p>
<p>These events can be registered on with &quot;reg_cb&quot;:</p>
<dl> 
<dt>stream_features =&gt; $node</dt> 
<dd>This event is sent when a stream feature (&lt;features&gt;) tag is received. $node is the AnyEvent::XMPP::Node object that represents the &lt;features&gt; tag.</dd> 
<dt>stream_pre_authentication</dt> 
<dd>This event is emitted after TLS/SSL was initiated (if enabled) and before any authentication happened. <p>The return value of the first event callback that is called decides what happens next. If it is true value the authentication continues. If it is undef or a false value authentication is stopped and you need to call &quot;authentication&quot; later. value</p> <p>This event is usually used when you want to do in-band registration, see also AnyEvent::XMPP::Ext::Registration.</p> </dd> 
<dt>stream_ready =&gt; $jid</dt> 
<dd>This event is sent if the XML stream has been established (and resources have been bound) and is ready for transmitting regular stanzas. <p>$jid is the bound jabber id.</p> </dd> 
<dt>error =&gt; $error</dt> 
<dd>This event is generated whenever some error occured. $error is an instance of AnyEvent::XMPP::Error. Trivial error reporting may look like this:  <pre>   $con-&gt;reg_cb (error =&gt; sub { warn &quot;xmpp error: &quot; . $_[1]-&gt;string . &quot;\n&quot; });
    </pre> <p>Basically this event is a collect event for all other error events.</p> </dd> 
<dt>stream_error =&gt; $error</dt> 
<dd>This event is sent if a XML stream error occured. $error is a AnyEvent::XMPP::Error::Stream object.</dd> 
<dt>xml_parser_error =&gt; $error</dt> 
<dd>This event is generated whenever the parser trips over XML that it can't read. $error is a AnyEvent::XMPP::Error::Parser object.</dd> 
<dt>tls_error</dt> 
<dd>This event is emitted when a TLS error occured on TLS negotiation. After this the connection will be disconnected.</dd> 
<dt>sasl_error =&gt; $error</dt> 
<dd>This event is emitted on SASL authentication error.</dd> 
<dt>iq_auth_error =&gt; $error</dt> 
<dd>This event is emitted when IQ authentication (XEP-0078) failed.</dd> 
<dt>bind_error =&gt; $error, $resource</dt> 
<dd>This event is generated when the stream was unable to bind to any or the in &quot;new&quot; specified resource. $error is a AnyEvent::XMPP::Error::IQ object. $resource is the errornous resource string or undef if none was received. <p>The &quot;condition&quot; of the $error might be one of: 'bad-request', 'not-allowed' or 'conflict'.</p> <p>Node: this is untested, I couldn't get the server to send a bind error to test this.</p> </dd> 
<dt>connect =&gt; $host, $port</dt> 
<dd>This event is generated when a successful TCP connect was performed to the domain passed to &quot;new&quot;. <p>Note: $host and $port might be different from the domain you passed to &quot;new&quot; if &quot;connect&quot; performed a SRV RR lookup.</p> <p>If this connection is lost a &quot;disconnect&quot; will be generated with the same $host and $port.</p> </dd> 
<dt>disconnect =&gt; $host, $port, $message</dt> 
<dd>This event is generated when the TCP connection was lost or another error occurred while writing or reading from it. <p>$message is a human readable error message for the failure. $host and $port were the host and port we were connected to.</p> <p>Note: $host and $port might be different from the domain you passed to &quot;new&quot; if &quot;connect&quot; performed a SRV RR lookup.</p> </dd> 
<dt>recv_stanza_xml =&gt; $node, $rstop</dt> 
<dd>This event is generated before any processing of a &quot;XML&quot; stanza happens. $node is the node of the stanza that is being processed, it's of type AnyEvent::XMPP::Node. <p>This method might not be as handy for debugging purposes as &quot;debug_recv&quot;.</p> <p>If you want to handle the stanza yourself and don't want this module to take care of it set a true value to the scalar referenced by $rstop.</p> </dd> 
<dt>send_stanza_data =&gt; $data</dt> 
<dd>This event is generated shortly before data is sent to the socket. $data contains a complete &quot;XML&quot; stanza or the end of stream closing tag. This method is useful for debugging purposes and I recommend using XML::Twig or something like that to display it nicely. <p>See also the event &quot;debug_send&quot;.</p> </dd> 
<dt>debug_send =&gt; $data</dt> 
<dd>This method is invoked whenever data is written out. This event is mostly the same as &quot;send_stanza_data&quot;.</dd> 
<dt>debug_recv =&gt; $data</dt> 
<dd>This method is invoked whenever a chunk of data was received. <p>It works to filter $data through XML::Twig for debugging display purposes sometimes, but as $data is some arbitrary chunk of bytes you might get a XML parse error (did I already mention that XMPP's application of &quot;XML&quot; sucks?).</p> <p>So you might want to use &quot;recv_stanza_xml&quot; to detect complete stanzas. Unfortunately &quot;recv_stanza_xml&quot; doesn't have the bytes anymore and just a data structure (AnyEvent::XMPP::Node).</p> </dd> 
<dt>send_buffer_empty</dt> 
<dd>This event is VERY useful if you want to wait (or at least be notified) when the output buffer is empty. If you got a bunch of messages to sent or even one and you want to do something when the output buffer is empty, you can wait for this event. It is emitted every time the output buffer is completely written out to the kernel. <p>Here is an example:</p>  <pre>   $con-&gt;reg_cb (send_buffer_empty =&gt; sub {
      $con-&gt;disconnect (&quot;wrote message, going to disconnect now...&quot;);
   });
   $con-&gt;send_message (&quot;Test message!&quot; =&gt; 'elmex@jabber.org', undef, 'chat');
    </pre> </dd> 
<dt>presence_xml =&gt; $node</dt> 
<dd>This event is sent when a presence stanza is received. $node is the AnyEvent::XMPP::Node object that represents the &lt;presence&gt; tag. <p>If you want to overtake the handling of the stanza, see &quot;iq_xml&quot; below.</p> </dd> 
<dt>message_xml =&gt; $node</dt> 
<dd>This event is sent when a message stanza is received. $node is the AnyEvent::XMPP::Node object that represents the &lt;message&gt; tag. <p>If you want to overtake the handling of the stanza, see &quot;iq_xml&quot; below.</p> </dd> 
<dt>iq_xml =&gt; $node</dt> 
<dd>This event is emitted when a iq stanza arrives. $node is the AnyEvent::XMPP::Node object that represents the &lt;iq&gt; tag. <p>If you want to overtake the handling of a stanza, you should register a callback for the &quot;before_iq_xml&quot; event and call the &quot;stop_event&quot; method. See also Object::Event. This is an example:</p>  <pre>   $con-&gt;reg_cb (before_iq_xml =&gt; sub {
      my ($con, $node) = @_;
      if (...) {
         # and stop_event will stop internal handling of the stanza:
         $con-&gt;stop_event;
      }
   });
    </pre> <p>Please note that if you overtake handling of a stanza none of the internal handling of that stanza will be done. That means you won't get events like &quot;iq_set_request_xml&quot; anymore.</p> </dd> 
<dt>iq_set_request_xml =&gt; $node, $rhandled</dt> 
 
<dt>iq_get_request_xml =&gt; $node, $rhandled</dt> 
<dd>These events are sent when an iq request stanza of type 'get' or 'set' is received. $type will either be 'get' or 'set' and $node will be the AnyEvent::XMPP::Node object of the iq tag. <p>To signal the stanza was handled set the scalar referenced by $rhandled to a true value. If the stanza was not handled an error iq will be generated.</p> </dd> 
<dt>iq_result_cb_exception =&gt; $exception</dt> 
<dd>If the $result_cb of a &quot;send_iq&quot; operation somehow threw a exception or failed this event will be generated.</dd> 
<dt>send_iq_hook =&gt; $id, $type, $attrs, \@create_cb</dt> 
<dd>This event lets you add any desired number of additional create callbacks to a IQ stanza that is about to be sent. <p>$id, $type are described in the documentation of &quot;send_iq&quot; of AnyEvent::XMPP::Writer. $attrs is the hashref to the %attrs hash that can be passed to &quot;send_iq&quot; and also has the exact same semantics as described in the documentation of &quot;send_iq&quot;.</p> <p>You can push values into &quot;create_cb&quot; (as documented for &quot;send_iq&quot;), for example a callback that fills the IQ.</p> <p>Example:</p>  <pre>   # this appends a &lt;test/&gt; element to all outgoing IQs
   # and also a &lt;test2/&gt; element to all outgoing IQs
   $con-&gt;reg_cb (send_iq_hook =&gt; sub {
      my ($con, $id, $type, $attrs, $create_cb) = @_;
      push @$create_cb, sub {
         my $w = shift; # $w is a XML::Writer instance
         $w-&gt;emptyTag ('test');
      };
      push @$create_cb, {
         node =&gt; { name =&gt; &quot;test2&quot; } # see also simxml() defined in AnyEvent::XMPP::Util
      };
   });
    </pre> </dd> 
<dt>send_message_hook =&gt; $id, $to, $type, $attrs, \@create_cb</dt> 
<dd>This event lets you add any desired number of additional create callbacks to a message stanza that is about to be sent. <p>$id, $to, $type and the hashref $attrs are described in the documentation for &quot;send_message&quot; of AnyEvent::XMPP::Writer ($attrs is %attrs there).</p> <p>To actually append something you need to push into &quot;create_cb&quot; as described in the &quot;send_iq_hook&quot; event above.</p> </dd> 
<dt>send_presence_hook =&gt; $id, $type, $attrs, \@create_cb</dt> 
<dd>This event lets you add any desired number of additional create callbacks to a presence stanza that is about to be sent. <p>$id, $type and the hashref $attrs are described in the documentation for &quot;send_presence&quot; of AnyEvent::XMPP::Writer ($attrs is %attrs there).</p> <p>To actually append something you need to push into &quot;create_cb&quot; as described in the &quot;send_iq_hook&quot; event above.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Robin Redeker, &quot;&lt;elmex at ta-sa.org&gt;&quot;, JID: &quot;&lt;elmex at jabber.org&gt;&quot;</p> <h2>CONTRIBUTORS</h2>
<p>melo - minor fixes</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007, 2008 Robin Redeker, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
