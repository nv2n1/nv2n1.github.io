---
title: "AnyEvent::RabbitMQ::Channel(3)"
name: "anyevent-rabbitmq-channel"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-rabbitmq-channel/"
description: "AnyEvent::RabbitMQ::Channel – Abstraction of an AMQP channel."
---

<p>AnyEvent::RabbitMQ::Channel – Abstraction of an AMQP channel.</p> <h2>SYNOPSIS</h2>
<pre><code>    my $ch = $rf-&gt;open_channel();
    $ch-&gt;declare_exchange(exchange =&gt; 'test_exchange');</code></pre><h2>DESCRIPTION</h2>
<p>A RabbitMQ channel.</p>
<p>A channel is a light-weight virtual connection within a TCP connection to a RabbitMQ broker.</p> <h2>ARGUMENTS FOR &quot;open_channel&quot;</h2>
<dl> 
<dt>on_close</dt> 
<dd>Callback invoked when the channel closes. Callback will be passed the incoming message that caused the close, if any.</dd> 
<dt>on_return</dt> 
<dd>Callback invoked when a mandatory or immediate message publish fails. Callback will be passed the incoming message, with accessors &quot;method_frame&quot;, &quot;header_frame&quot;, and &quot;body_frame&quot;.</dd>
</dl> <h2>METHODS</h2> <h3>declare_exchange (%args)</h3>
<p>Declare an exchange (to publish messages to) on the server.</p>
<p>Arguments:</p>
<dl> 
<dt>on_success</dt> 
 
<dt>on_failure</dt> 
 
<dt>type</dt> 
<dd>Default 'direct'</dd> 
<dt>passive</dt> 
<dd>Default 0</dd> 
<dt>durable</dt> 
<dd>Default 0</dd> 
<dt>auto_delete</dt> 
<dd>Default 0</dd> 
<dt>internal</dt> 
<dd>Default 0</dd> 
<dt>exchange</dt> 
<dd>The name of the exchange</dd>
</dl> <h3>bind_exchange</h3>
<p>Binds an exchange to another exchange, with a routing key.</p>
<p>Arguments:</p>
<dl> 
<dt>source</dt> 
<dd>The name of the source exchange to bind</dd> 
<dt>destination</dt> 
<dd>The name of the destination exchange to bind</dd> 
<dt>routing_key</dt> 
<dd>The routing key to bind with</dd>
</dl> <h3>unbind_exchange</h3> <h3>delete_exchange</h3> <h3>declare_queue</h3>
<p>Declare a queue (create it if it doesn't exist yet) for publishing messages to on the server.</p>

<pre>  my $done    = AnyEvent-&gt;condvar;
  $channel-&gt;declare_queue(
     exchange    =&gt; $queue_exchange,
     queue       =&gt; $queueName,
     durable     =&gt; 0,
     auto_delete =&gt; 1,
     passive     =&gt; 0,
     arguments   =&gt; { 'x-expires' =&gt; 0, },
     on_success  =&gt; sub { $done-&gt;send; },
     on_failure  =&gt; sub {
         say &quot;Unable to create queue $queueName&quot;;
         $done-&gt;send;
     },
  );
  $done-&gt;recv;
</pre>
<p>Arguments:</p>
<dl> 
<dt>queue</dt> 
<dd>Name of the queue to be declared. If the queue name is the empty string, RabbitMQ will create a unique name for the queue. This is useful for temporary/private reply queues.</dd> 
<dt>on_success</dt> 
<dd>Callback that is called when the queue was declared successfully. The argument to the callback is of type Net::AMQP::Frame::Method. To get the name of the Queue (if you declared it with an empty name), you can say  <pre>    on_success =&gt; sub {
        my $method = shift;
        my $name   = $method-&gt;method_frame-&gt;queue;
    };
    </pre> </dd> 
<dt>on_failure</dt> 
<dd>Callback that is called when the declaration of the queue has failed.</dd> 
<dt>auto_delete</dt> 
<dd>0 or 1, default 0</dd> 
<dt>passive</dt> 
<dd>0 or 1, default 0</dd> 
<dt>durable</dt> 
<dd>0 or 1, default 0</dd> 
<dt>exclusive</dt> 
<dd>0 or 1, default 0</dd> 
<dt>no_ack</dt> 
<dd>0 or 1, default 1</dd> 
<dt>ticket</dt> 
<dd>default 0</dd> 
<dt>arguments</dt> 
<dd>&quot;arguments&quot; is a hashref of additional parameters which RabbitMQ extensions may use. This list is not complete and your RabbitMQ server configuration will determine which arguments are valid and how they act.</dd>
</dl> <dl> 
<dt>x-expires</dt> 
<dd>The queue will automatically be removed after being idle for this many milliseconds. <p>Default of 0 disables automatic queue removal.</p> </dd>
</dl>  <h3>bind_queue</h3>
<p>Binds a queue to an exchange, with a routing key.</p>
<p>Arguments:</p>
<dl> 
<dt>queue</dt> 
<dd>The name of the queue to bind</dd> 
<dt>exchange</dt> 
<dd>The name of the exchange to bind</dd> 
<dt>routing_key</dt> 
<dd>The routing key to bind with</dd>
</dl> <h3>unbind_queue</h3> <h3>purge_queue</h3>
<p>Flushes the contents of a queue.</p> <h3>delete_queue</h3>
<p>Deletes a queue. The queue may not have any active consumers.</p> <h3>consume</h3>
<p>Subscribe to consume messages from a queue.</p>
<p>Arguments:</p>
<dl> 
<dt>queue</dt> 
<dd>The name of the queue to be consumed from.</dd> 
<dt>on_consume</dt> 
<dd>Callback called with an argument of the message which has been consumed. <p>The message is a hash reference, where the value to key &quot;header&quot; is an object of type Net::AMQP::Protocol::Basic::ContentHeader, body is a Net::AMQP::Frame::Body, and &quot;deliver&quot; a Net::AMQP::Frame::Method.</p> </dd> 
<dt>on_cancel</dt> 
<dd>Callback called if consumption is cancelled. This may be at client request or as a side effect of queue deletion. (Notification of queue deletion is a RabbitMQ extension.)</dd> 
<dt>consumer_tag</dt> 
<dd>Identifies this consumer, will be auto-generated if you do not provide it, but you must supply a value if you want to be able to later cancel the subscription.</dd> 
<dt>on_success</dt> 
<dd>Callback called if the subscription was successful (before the first message is consumed).</dd> 
<dt>on_failure</dt> 
<dd>Callback called if the subscription fails for any reason.</dd> 
<dt>no_ack</dt> 
<dd>Pass through the &quot;no_ack&quot; flag. Defaults to 1. If set to 1, the server will not expect messages to be acknowledged.</dd>
</dl> <h3>publish</h3>
<p>Publish a message to an exchange.</p>
<p>Arguments:</p>
<dl> 
<dt>exchange</dt> 
<dd>The name of the exchange to send the message to.</dd> 
<dt>routing_key</dt> 
<dd>The routing key with which to publish the message.</dd> 
<dt>header</dt> 
<dd>Hash of AMQP message header info, including the confusingly similar element &quot;headers&quot;, which may contain arbitrary string key/value pairs.</dd> 
<dt>body</dt> 
<dd>The text body of the message to send.</dd> 
<dt>mandatory</dt> 
<dd>Boolean; if true, then if the message doesn't land in a queue (e.g. the exchange has no bindings), it will be &quot;returned.&quot; (see &quot;on_return&quot;)</dd> 
<dt>immediate</dt> 
<dd>Boolean; if true, then if the message cannot be delivered directly to a consumer, it will be &quot;returned.&quot; (see &quot;on_return&quot;)</dd> 
<dt>on_ack</dt> 
<dd>Callback called with the frame that acknowledges receipt (if channel is in confirm mode), typically Net::AMQP::Protocol::Basic::Ack.</dd> 
<dt>on_nack</dt> 
<dd>Callback called with the frame that declines receipt (if the channel is in confirm mode), typically Net::AMQP::Protocol::Basic::Nack or Net::AMQP::Protocol::Channel::Close.</dd> 
<dt>on_return</dt> 
<dd>In AMQP, a &quot;returned&quot; message is one that cannot be delivered in compliance with the &quot;immediate&quot; or &quot;mandatory&quot; flags. <p>If in confirm mode, this callback will be called with the frame that reports message return, typically Net::AMQP::Protocol::Basic::Return. If confirm mode is off or this callback is not provided, then the channel or connection objects' on_return callbacks (if any), will be called instead.</p> <p>NOTE: If confirm mode is on, the on_ack or on_nack callback will be called whether or not on_return is called first.</p> </dd>
</dl> <h3>cancel</h3>
<p>Cancel a queue subscription.</p>
<p>Note that the cancellation <b>will not</b> take place at once, and further messages may be consumed before the subscription is cancelled. No further messages will be consumed after the on_success callback has been called.</p>
<p>Arguments:</p>
<dl> 
<dt>consumer_tag</dt> 
<dd>Identifies this consumer, needs to be the value supplied when the queue is initially consumed from.</dd> 
<dt>on_success</dt> 
<dd>Callback called if the subscription was successfully cancelled.</dd> 
<dt>on_failure</dt> 
<dd>Callback called if the subscription could not be cancelled for any reason.</dd>
</dl> <h3>get</h3>
<p>Try to get a single message from a queue.</p>
<p>Arguments:</p>
<dl> 
<dt>queue</dt> 
<dd>Mandatory. Name of the queue to try to receive a message from.</dd> 
<dt>on_success</dt> 
<dd>Will be called either with either a message, or, if the queue is empty, a notification that there was nothing to collect from the queue.</dd> 
<dt>on_failure</dt> 
<dd>This callback will be called if an error is signalled on this channel.</dd> 
<dt>no_ack</dt> 
<dd>0 or 1, default 1</dd>
</dl> <h3>ack</h3> <h3>qos</h3> <h3>confirm</h3>
<p>Put channel into confirm mode. In confirm mode, publishes are confirmed by the server, so the on_ack callback of publish works.</p> <h3>recover</h3> <h3>select_tx</h3> <h3>commit_tx</h3> <h3>rollback_tx</h3> <h2>AUTHOR, COPYRIGHT AND LICENSE</h2>
<p>See AnyEvent::RabbitMQ for author(s), copyright and license.</p>
