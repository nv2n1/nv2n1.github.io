---
title: "Net::Stomp(3)"
name: "net-stomp"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-stomp/"
description: "Net::Stomp – A Streaming Text Orientated Messaging Protocol Client"
---

<p>Net::Stomp – A Streaming Text Orientated Messaging Protocol Client</p> <h2>SYNOPSIS</h2>
<pre><code>  # send a message to the queue 'foo'
  use Net::Stomp;
  my $stomp = Net::Stomp-&gt;new( { hostname =&gt; 'localhost', port =&gt; '61613' } );
  $stomp-&gt;connect( { login =&gt; 'hello', passcode =&gt; 'there' } );
  $stomp-&gt;send(
      { destination =&gt; '/queue/foo', body =&gt; 'test message' } );
  $stomp-&gt;disconnect;
  # subscribe to messages from the queue 'foo'
  use Net::Stomp;
  my $stomp = Net::Stomp-&gt;new( { hostname =&gt; 'localhost', port =&gt; '61613' } );
  $stomp-&gt;connect( { login =&gt; 'hello', passcode =&gt; 'there' } );
  $stomp-&gt;subscribe(
      {   destination             =&gt; '/queue/foo',
          'ack'                   =&gt; 'client',
          'activemq.prefetchSize' =&gt; 1
      }
  );
  while (1) {
    my $frame = $stomp-&gt;receive_frame;
    if (!defined $frame) {
      # maybe log connection problems
      next; # will reconnect automatically
    }
    warn $frame-&gt;body; # do something here
    $stomp-&gt;ack( { frame =&gt; $frame } );
  }
  $stomp-&gt;disconnect;
  # write your own frame
  my $frame = Net::Stomp::Frame-&gt;new(
       { command =&gt; $command, headers =&gt; $conf, body =&gt; $body } );
  $self-&gt;send_frame($frame);
  # connect with failover supporting similar URI to ActiveMQ
  $stomp = Net::Stomp-&gt;new({ failover =&gt; "failover://tcp://primary:61616" })
  # "?randomize=..." and other parameters are ignored currently
  $stomp = Net::Stomp-&gt;new({ failover =&gt; "failover:(tcp://primary:61616,tcp://secondary:61616)?randomize=false" })
  # Or in a more natural perl way
  $stomp = Net::Stomp-&gt;new({ hosts =&gt; [
    { hostname =&gt; 'primary', port =&gt; 61616 },
    { hostname =&gt; 'secondary', port =&gt; 61616 },
  ] });</code></pre><h2>DESCRIPTION</h2>
<p>This module allows you to write a Stomp client. Stomp is the Streaming Text Orientated Messaging Protocol (or the Protocol Briefly Known as TTMP and Represented by the symbol :ttmp). It's a simple and easy to implement protocol for working with Message Orientated Middleware from any language. Net::Stomp is useful for talking to Apache ActiveMQ, an open source (Apache 2.0 licensed) Java Message Service 1.1 (JMS) message broker packed with many enterprise features.</p>
<p>A Stomp frame consists of a command, a series of headers and a body - see Net::Stomp::Frame for more details.</p>
<p>For details on the protocol see &lt;https://stomp.github.io/&gt;.</p>
<p>In long-lived processes, you can use a new &quot;Net::Stomp&quot; object to send each message, but it's more polite to the broker to keep a single object around and re-use it for multiple messages; this reduce the number of TCP connections that have to be established. &quot;Net::Stomp&quot; tries very hard to re-connect whenever something goes wrong.</p> <h3>ActiveMQ-specific suggestions</h3>
<p>To enable the ActiveMQ Broker for Stomp add the following to the activemq.xml configuration inside the &lt;transportConnectors&gt; section:</p>

<pre>  &lt;transportConnector name=&quot;stomp&quot; uri=&quot;stomp://localhost:61613&quot;/&gt;
</pre>
<p>To enable the ActiveMQ Broker for Stomp and SSL add the following inside the &lt;transportConnectors&gt; section:</p>

<pre>  &lt;transportConnector name=&quot;stomp+ssl&quot; uri=&quot;stomp+ssl://localhost:61612&quot;/&gt;
</pre>
<p>For details on Stomp in ActiveMQ See &lt;http://activemq.apache.org/stomp.html&gt;.</p> <h2>CONSTRUCTOR</h2> <h3>&quot;new&quot;</h3>
<p>The constructor creates a new object. You must pass in a hostname and a port or set a failover configuration:</p>

<pre>  my $stomp = Net::Stomp-&gt;new( { hostname =&gt; 'localhost', port =&gt; '61613' } );
</pre>
<p>If you want to use SSL, make sure you have IO::Socket::SSL and pass in the SSL flag:</p>

<pre>  my $stomp = Net::Stomp-&gt;new( {
    hostname =&gt; 'localhost',
    port     =&gt; '61612',
    ssl      =&gt; 1,
  } );
</pre>
<p>If you want to pass in IO::Socket::SSL options:</p>

<pre>  my $stomp = Net::Stomp-&gt;new( {
    hostname    =&gt; 'localhost',
    port        =&gt; '61612',
    ssl         =&gt; 1,
    ssl_options =&gt; { SSL_cipher_list =&gt; 'ALL:!EXPORT' },
  } );
</pre>
<p><i>Failover</i></p>
<p>There is some failover support in &quot;Net::Stomp&quot;. You can specify &quot;&quot;failover&quot;&quot; in a similar manner to ActiveMQ (&lt;http://activemq.apache.org/failover-transport-reference.html&gt;) for similarity with Java configs or using a more natural method to Perl of passing in an array-of-hashrefs in the &quot;hosts&quot; parameter. The &quot;ssl&quot; and &quot;ssl_options&quot; parameters are inherited by all hosts.</p>
<p>When &quot;Net::Stomp&quot; connects the first time, upon construction, it will simply try each host in the list, stopping at the first one that accepts the connection, dying if no connection attempt is successful. You can set &quot;&quot;initial_reconnect_attempts&quot;&quot; to 0 to mean &quot;keep looping forever&quot;, or to an integer value to mean &quot;only go through the list of hosts this many times&quot; (the default value is therefore 1).</p>
<p>When &quot;Net::Stomp&quot; notices that the connection has been lost (inside &quot;&quot;send_frame&quot;&quot; or &quot;&quot;receive_frame&quot;&quot;), it will try to re-connect. In this case, the number of connection attempts will be limited by &quot;&quot;reconnect_attempts&quot;&quot;, which defaults to 0, meaning &quot;keep trying forever&quot;.</p>
<p><i>Reconnect on </i><i>&quot;fork&quot;</i></p>
<p>By default Net::Stomp will reconnect, using a different socket, if the process &quot;fork&quot;s. This avoids problems when parent &amp; child write to the socket at the same time. If, for whatever reason, you don't want this to happen, set &quot;&quot;reconnect_on_fork&quot;&quot; to 0 (either as a constructor parameter, or by calling the method).</p> <h2>ATTRIBUTES</h2>
<p>These can be passed as constructor parameters, or used as read/write accessors.</p> <h3>&quot;hostname&quot;</h3>
<p>If you want to connect to a single broker, you can specify its hostname here. If you modify this value during the lifetime of the object, the new value will be used for the subsequent reconnect attempts.</p> <h3>&quot;port&quot;</h3>
<p>If you want to connect to a single broker, you can specify its port here. If you modify this value during the lifetime of the object, the new value will be used for the subsequent reconnect attempts.</p> <h3>&quot;socket_options&quot;</h3>
<p>Optional hashref, it will be passed to the IO::Socket::IP, IO::Socket::SSL, or IO::Socket::INET constructor every time we need to get a socket.</p>
<p>In addition to the various options supported by those classes, you can set &quot;keep_alive&quot; to a true value, which will enable TCP-level keep-alive on the socket (see the TCP Keepalive HOWTO &lt;http://www.tldp.org/HOWTO/html_single/TCP-Keepalive-HOWTO/&gt; for some information on that feature).</p> <h3>&quot;ssl&quot;</h3>
<p>Boolean, defaults to false, whether we should use SSL to talk to the single broker. If you modify this value during the lifetime of the object, the new value will be used for the subsequent reconnect attempts.</p> <h3>&quot;ssl_options&quot;</h3>
<p>Options to pass to IO::Socket::SSL when connecting via SSL to the single broker. If you modify this value during the lifetime of the object, the new value will be used for the subsequent reconnect attempts.</p> <h3>&quot;failover&quot;</h3>
<p>Modifying this attribute after the object has been constructed has no effect. Pass this as a constructor parameter only. Its value must be a URL (as a string) in the form:</p>

<pre>   failover://(tcp://$hostname1:$port1,tcp://$hostname2:$port,...)
</pre>
<p>This is equivalent to setting &quot;&quot;hosts&quot;&quot; to:</p>

<pre>  [ { hostname =&gt; $hostname1, port =&gt; $port1 },
    { hostname =&gt; $hostname2, port =&gt; $port2 } ]
</pre>
<p>If the &quot;ssl&quot; and &quot;ssl_options&quot; constructor parameters are used with &quot;failover&quot; the SSL settings are applied for all hosts.</p> <h3>&quot;hosts&quot;</h3>
<p>Arrayref of hashrefs, each having a &quot;hostname&quot; key and a &quot;port&quot; key, and optionall &quot;ssl&quot; and &quot;ssl_options&quot;. Connections will be attempted in order, looping around if necessary, depending on the values of &quot;&quot;initial_reconnect_attempts&quot;&quot; and &quot;&quot;reconnect_attempts&quot;&quot;.</p> <h3>&quot;current_host&quot;</h3>
<p>If using multiple hosts, this is the index (inside the &quot;&quot;hosts&quot;&quot; array) of the one we're currently connected to.</p> <h3>&quot;logger&quot;</h3>
<p>Optional logger object, the default one is a Log::Any logger. You can pass in any object with the same API, or configure Log::Any::Adapter to route the messages to whatever logging system you need.</p> <h3>&quot;reconnect_on_fork&quot;</h3>
<p>Boolean, defaults to true. Reconnect if a method is being invoked from a different process than the one that created the object. Don't change this unless you really know what you're doing.</p> <h3>&quot;initial_reconnect_attempts&quot;</h3>
<p>Integer, how many times to loop through the &quot;&quot;hosts&quot;&quot; trying to connect, before giving up and throwing an exception, during the construction of the object. Defaults to 1. 0 means &quot;keep trying forever&quot;. Between each connection attempt there will be a sleep of &quot;&quot;connect_delay&quot;&quot; seconds.</p> <h3>&quot;reconnect_attempts&quot;</h3>
<p>Integer, how many times to loop through the &quot;&quot;hosts&quot;&quot; trying to connect, before giving up and throwing an exception, during &quot;&quot;send_frame&quot;&quot; or &quot;&quot;receive_frame&quot;&quot;. Defaults to 0, meaning &quot;keep trying forever&quot;. Between each connection attempt there will be a sleep of &quot;&quot;connect_delay&quot;&quot; seconds.</p> <h3>&quot;connect_delay&quot;</h3>
<p>Integer, defaults to 5. How many seconds to sleep between connection attempts to brokers.</p> <h3>&quot;timeout&quot;</h3>
<p>Integer, in seconds, defaults to &quot;undef&quot;. The default timeout for read operations. &quot;undef&quot; means &quot;wait forever&quot;.</p> <h3>&quot;receipt_timeout&quot;</h3>
<p>Integer, in seconds, defaults to &quot;undef&quot;. The default timeout while waiting for a receipt (in &quot;&quot;send_with_receipt&quot;&quot; and &quot;&quot;send_transactional&quot;&quot;). If &quot;undef&quot;, the global &quot;&quot;timeout&quot;&quot; is used.</p> <h2>METHODS</h2> <h3>&quot;connect&quot;</h3>
<p>This starts the Stomp session with the Stomp server. You may pass in a &quot;login&quot; and &quot;passcode&quot; options, plus whatever other headers you may need (e.g. &quot;client-id&quot;, &quot;host&quot;).</p>

<pre>  $stomp-&gt;connect( { login =&gt; 'hello', passcode =&gt; 'there' } );
</pre>
<p>Returns the frame that the server responded with (or &quot;undef&quot; if the connection was lost). If that frame's command is not &quot;CONNECTED&quot;, something went wrong.</p> <h3>&quot;send&quot;</h3>
<p>This sends a message to a queue or topic. You must pass in a destination and a body (which must be a string of bytes). You can also pass whatever other headers you may need (e.g. &quot;transaction&quot;).</p>

<pre>  $stomp-&gt;send( { destination =&gt; '/queue/foo', body =&gt; 'test message' } );
</pre>
<p>It's probably a good idea to pass a &quot;content-length&quot; corresponding to the byte length of the &quot;body&quot;; this is necessary if the &quot;body&quot; contains a byte 0.</p>
<p>Always returns a true value. It automatically reconnects if writing to the socket fails.</p> <h3>&quot;send_with_receipt&quot;</h3>
<p>This sends a message asking for a receipt, and returns false if the receipt of the message is not acknowledged by the server:</p>

<pre>  $stomp-&gt;send_with_receipt(
      { destination =&gt; '/queue/foo', body =&gt; 'test message' }
  ) or die &quot;Couldn't send the message!&quot;;
</pre>
<p>If using ActiveMQ, you might also want to make the message persistent:</p>

<pre>  $stomp-&gt;send_transactional(
      { destination =&gt; '/queue/foo', body =&gt; 'test message', persistent =&gt; 'true' }
  ) or die &quot;Couldn't send the message!&quot;;
</pre>
<p>The actual frame sequence for a successful sending is:</p>

<pre>  -&gt; SEND
  &lt;- RECEIPT
</pre>
<p>The actual frame sequence for a failed sending is:</p>

<pre>  -&gt; SEND
  &lt;- anything but RECEIPT
</pre>
<p>If you are using this connection only to send (i.e. you've never called &quot;&quot;subscribe&quot;&quot;), the only thing that could be received instead of a &quot;RECEIPT&quot; is an &quot;ERROR&quot; frame, but if you subscribed, the broker may well send a &quot;MESSAGE&quot; before sending the &quot;RECEIPT&quot;. <b>DO NOT</b> use this method on a connection used for receiving.</p>
<p>If you want to see the &quot;RECEIPT&quot; or &quot;ERROR&quot; frame, pass a scalar as a second parameter to the method, and it will be set to the received frame:</p>

<pre>  my $success = $stomp-&gt;send_transactional(
      { destination =&gt; '/queue/foo', body =&gt; 'test message' },
      $received_frame,
  );
  if (not $success) { warn $received_frame-&gt;as_string }
</pre>
<p>You can specify a &quot;timeout&quot; in the parametrs, just like for &quot;&quot;received_frame&quot;&quot;. This function will wait for that timeout, or for &quot;&quot;receipt_timeout&quot;&quot;, or for &quot;&quot;timeout&quot;&quot;, whichever is defined, or forever, if none is defined.</p> <h3>&quot;send_transactional&quot;</h3>
<p>This sends a message in transactional mode and returns false if the receipt of the message is not acknowledged by the server:</p>

<pre>  $stomp-&gt;send_transactional(
      { destination =&gt; '/queue/foo', body =&gt; 'test message' }
  ) or die &quot;Couldn't send the message!&quot;;
</pre>
<p>If using ActiveMQ, you might also want to make the message persistent:</p>

<pre>  $stomp-&gt;send_transactional(
      { destination =&gt; '/queue/foo', body =&gt; 'test message', persistent =&gt; 'true' }
  ) or die &quot;Couldn't send the message!&quot;;
</pre>
<p>&quot;send_transactional&quot; just wraps &quot;send_with_receipt&quot; in a STOMP transaction.</p>
<p>The actual frame sequence for a successful sending is:</p>

<pre>  -&gt; BEGIN
  -&gt; SEND
  &lt;- RECEIPT
  -&gt; COMMIT
</pre>
<p>The actual frame sequence for a failed sending is:</p>

<pre>  -&gt; BEGIN
  -&gt; SEND
  &lt;- anything but RECEIPT
  -&gt; ABORT
</pre>
<p>If you are using this connection only to send (i.e. you've never called &quot;&quot;subscribe&quot;&quot;), the only thing that could be received instead of a &quot;RECEIPT&quot; is an &quot;ERROR&quot; frame, but if you subscribed, the broker may well send a &quot;MESSAGE&quot; before sending the &quot;RECEIPT&quot;. <b>DO NOT</b> use this method on a connection used for receiving.</p>
<p>If you want to see the &quot;RECEIPT&quot; or &quot;ERROR&quot; frame, pass a scalar as a second parameter to the method, and it will be set to the received frame:</p>

<pre>  my $success = $stomp-&gt;send_transactional(
      { destination =&gt; '/queue/foo', body =&gt; 'test message' },
      $received_frame,
  );
  if (not $success) { warn $received_frame-&gt;as_string }
</pre>
<p>You can specify a &quot;timeout&quot; in the parametrs, just like for &quot;&quot;received_frame&quot;&quot;. This function will wait for that timeout, or for &quot;&quot;receipt_timeout&quot;&quot;, or for &quot;&quot;timeout&quot;&quot;, whichever is defined, or forever, if none is defined.</p> <h3>&quot;disconnect&quot;</h3>
<p>This disconnects from the Stomp server:</p>

<pre>  $stomp-&gt;disconnect;
</pre>
<p>If you call any other method after this, a new connection will be established automatically (to the next failover host, if there's more than one).</p>
<p>Always returns a true value.</p> <h3>&quot;subscribe&quot;</h3>
<p>This subscribes you to a queue or topic. You must pass in a &quot;destination&quot;.</p>
<p>Always returns a true value.</p>
<p>The acknowledge mode (header &quot;ack&quot;) defaults to &quot;auto&quot;, which means that frames will be considered delivered after they have been sent to a client. The other option is &quot;client&quot;, which means that messages will only be considered delivered after the client specifically acknowledges them with an ACK frame (see &quot;&quot;ack&quot;&quot;).</p>
<p>When &quot;Net::Stomp&quot; reconnects after a failure, all subscriptions will be re-instated, each with its own options.</p>
<p>Other options:</p>
<dl> 
<dt>&quot;selector&quot;</dt> 
<dd>Specifies a JMS Selector using SQL 92 syntax as specified in the JMS 1.1 specification. This allows a filter to be applied to each message as part of the subscription.</dd> 
<dt>&quot;id&quot;</dt> 
<dd>A unique identifier for this subscription. Very useful if you subscribe to the same destination more than once (e.g. with different selectors), so that messages arriving will have a &quot;subscription&quot; header with this value if they arrived because of this subscription.</dd> 
<dt>&quot;activemq.dispatchAsync&quot;</dt> 
<dd>Should messages be dispatched synchronously or asynchronously from the producer thread for non-durable topics in the broker. For fast consumers set this to false. For slow consumers set it to true so that dispatching will not block fast consumers.</dd> 
<dt>&quot;activemq.exclusive&quot;</dt> 
<dd>Would I like to be an Exclusive Consumer on a queue.</dd> 
<dt>&quot;activemq.maximumPendingMessageLimit&quot;</dt> 
<dd>For Slow Consumer Handling on non-durable topics by dropping old messages - we can set a maximum pending limit which once a slow consumer backs up to this high water mark we begin to discard old messages.</dd> 
<dt>&quot;activemq.noLocal&quot;</dt> 
<dd>Specifies whether or not locally sent messages should be ignored for subscriptions. Set to true to filter out locally sent messages.</dd> 
<dt>&quot;activemq.prefetchSize&quot;</dt> 
<dd>Specifies the maximum number of pending messages that will be dispatched to the client. Once this maximum is reached no more messages are dispatched until the client acknowledges a message. Set to 1 for very fair distribution of messages across consumers where processing messages can be slow.</dd> 
<dt>&quot;activemq.priority&quot;</dt> 
<dd>Sets the priority of the consumer so that dispatching can be weighted in priority order.</dd> 
<dt>&quot;activemq.retroactive&quot;</dt> 
<dd>For non-durable topics do you wish this subscription to the retroactive.</dd> 
<dt>&quot;activemq.subscriptionName&quot;</dt> 
<dd>For durable topic subscriptions you must specify the same &quot;&quot;client-id&quot;&quot; on the connection and &quot;&quot;subscriptionName&quot;&quot; on the subscribe.</dd>
</dl>

<pre>  $stomp-&gt;subscribe(
      {   destination             =&gt; '/queue/foo',
          'ack'                   =&gt; 'client',
          'activemq.prefetchSize' =&gt; 1
      }
  );
</pre> <h3>&quot;unsubscribe&quot;</h3>
<p>This unsubscribes you to a queue or topic. You must pass in a &quot;destination&quot; or an &quot;id&quot;:</p>

<pre>  $stomp-&gt;unsubcribe({ destination =&gt; '/queue/foo' });
</pre>
<p>Always returns a true value.</p> <h3>&quot;receive_frame&quot;</h3>
<p>This blocks and returns you the next Stomp frame, or &quot;undef&quot; if there was a connection problem.</p>

<pre>  my $frame = $stomp-&gt;receive_frame;
  warn $frame-&gt;body; # do something here
</pre>
<p>By default this method will block until a frame can be returned, or for however long the &quot;timeout&quot; attribue says. If you wish to wait for a specified time pass a &quot;timeout&quot; argument:</p>

<pre>  # Wait half a second for a frame, else return undef
  $stomp-&gt;receive_frame({ timeout =&gt; 0.5 })
</pre> <h3>&quot;can_read&quot;</h3>
<p>This returns whether there is new data waiting to be read from the STOMP server. Optionally takes a timeout in seconds:</p>

<pre>  my $can_read = $stomp-&gt;can_read;
  my $can_read = $stomp-&gt;can_read({ timeout =&gt; '0.1' });
</pre>
<p>&quot;undef&quot; says block until something can be read, 0 says to poll and return immediately. This method ignores the value of the &quot;timeout&quot; attribute.</p> <h3>&quot;ack&quot;</h3>
<p>This acknowledges that you have received and processed a frame <i>and</i> <i>all frames before it</i> (if you are using client acknowledgements):</p>

<pre>  $stomp-&gt;ack( { frame =&gt; $frame } );
</pre>
<p>Always returns a true value.</p> <h3>&quot;nack&quot;</h3>
<p>This informs the remote end that you have been unable to process a received frame (if you are using client acknowledgements) (See individual stomp server documentation for information about additional fields that can be passed to alter NACK behavior):</p>

<pre>  $stomp-&gt;nack( { frame =&gt; $frame } );
</pre>
<p>Always returns a true value.</p> <h3>&quot;send_frame&quot;</h3>
<p>If this module does not provide enough help for sending frames, you may construct your own frame and send it:</p>

<pre>  # write your own frame
  my $frame = Net::Stomp::Frame-&gt;new(
       { command =&gt; $command, headers =&gt; $conf, body =&gt; $body } );
  $self-&gt;send_frame($frame);
</pre>
<p>This is the method used by all the other methods that send frames. It will keep trying to send the frame as hard as it can, reconnecting if the connection breaks (limited by &quot;&quot;reconnect_attempts&quot;&quot;). If no connection can be established, and &quot;&quot;reconnect_attempts&quot;&quot; is not 0, this method will &quot;die&quot;.</p>
<p>Always returns an empty list.</p> <h2>SEE ALSO</h2>
<p>Net::Stomp::Frame.</p> <h2>SOURCE REPOSITORY</h2>
<p>https://github.com/dakkar/Net-Stomp</p> <h2>AUTHORS</h2>
<p>Leon Brocard &lt;acme@astray.com&gt;, Thom May &lt;thom.may@betfair.com&gt;, Michael S. Fischer &lt;michael@dynamine.net&gt;, Ash Berlin &lt;ash_github@firemirror.com&gt;</p> <h2>CONTRIBUTORS</h2>
<p>Paul Driver &lt;frodwith@cpan.org&gt;, Andreas Faafeng &lt;aff@cpan.org&gt;, Vigith Maurice &lt;vigith@yahoo-inc.com&gt;, Stephen Fralich &lt;sjf4@uw.edu&gt;, Squeeks &lt;squeek@cpan.org&gt;, Chisel Wright &lt;chisel@chizography.net&gt;, Gianni Ceccarelli &lt;dakkar@thenautilus.net&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006-9, Leon Brocard Copyright (C) 2009, Thom May, Betfair.com Copyright (C) 2010, Ash Berlin, Net-a-Porter.com Copyright (C) 2010, Michael S. Fischer</p>
<p>This module is free software; you can redistribute it or modify it under the same terms as Perl itself.</p>
