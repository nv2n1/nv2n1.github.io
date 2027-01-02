---
title: "Mojo::RabbitMQ::Client::Channel(3)"
name: "mojo-rabbitmq-client-channel"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-rabbitmq-client-channel/"
description: "Mojo::RabbitMQ::Client::Channel – handles all channel related methods"
---

<p>Mojo::RabbitMQ::Client::Channel – handles all channel related methods</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::RabbitMQ::Client::Channel;
  my $channel = Mojo::RabbitMQ::Client::Channel-&gt;new();
  $channel-&gt;catch(sub { warn "Some channel error occurred: " . $_[1] });
  $channel-&gt;on(
    open =&gt; sub {
      my ($channel) = @_;
      ...
    }
  );
  $channel-&gt;on(close =&gt; sub { warn "Channel closed" });
  $client-&gt;open_channel($channel);</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::RabbitMQ::Client::Channel allows one to call all channel related methods.</p> <h2>EVENTS</h2>
<p>Mojo::RabbitMQ::Client::Channel inherits all events from Mojo::EventEmitter and can emit the following new ones.</p> <h3>open</h3>
<pre>  $channel-&gt;on(open =&gt; sub {
    my ($channel) = @_;
    ...
  });
</pre>
<p>Emitted when channel receives Open-Ok.</p> <h3>close</h3>
<pre>  $channel-&gt;on(close=&gt; sub {
    my ($channel, $frame) = @_;
    ...
  });
</pre>
<p>Emitted when channel gets closed, $frame contains close reason.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::RabbitMQ::Client::Channel has following attributes.</p> <h3>id</h3>
<pre>  my $id = $channel-&gt;id;
  $channel-&gt;id(20810);
</pre>
<p>If not set, Mojo::RabbitMQ::Client sets it to next free number when channel is opened.</p> <h3>is_open</h3>
<pre>  $channel-&gt;is_open ? &quot;Channel is open&quot; : &quot;Channel is closed&quot;;
</pre> <h3>is_active</h3>
<pre>  $channel-&gt;is_active ? &quot;Channel is active&quot; : &quot;Channel is not active&quot;;
</pre>
<p>This can be modified on reception of Channel-Flow.</p> <h3>client</h3>
<pre>  my $client = $channel-&gt;client;
  $channel-&gt;client($client);
</pre> <h2>METHODS</h2>
<p>Mojo::RabbitMQ::Client::Channel inherits all methods from Mojo::EventEmitter and implements the following new ones.</p> <h3>close</h3>
<pre>  $channel-&gt;close;
</pre>
<p>Cancels all consumers and closes channel afterwards.</p> <h3>declare_exchange</h3>
<pre>  my $exchange = $channel-&gt;declare_exchange(
    exchange =&gt; 'mojo',
    type =&gt; 'fanout',
    durable =&gt; 1,
    ...
  )-&gt;deliver;
</pre>
<p>Verify exchange exists, create if needed.</p>
<p>This method creates an exchange if it does not already exist, and if the exchange exists, verifies that it is of the correct and expected class.</p>
<p>Following arguments are accepted:</p>
<dl> 
<dt>exchange</dt> 
<dd>Unique exchange name</dd> 
<dt>type</dt> 
<dd>Each exchange belongs to one of a set of exchange types implemented by the server. The exchange types define the functionality of the exchange - i.e. how messages are routed through it. It is not valid or meaningful to attempt to change the type of an existing exchange.</dd> 
<dt>passive</dt> 
<dd>If set, the server will reply with Declare-Ok if the exchange already exists with the same name, and raise an error if not. The client can use this to check whether an exchange exists without modifying the server state. When set, all other method fields except name and no-wait are ignored. A declare with both passive and no-wait has no effect. Arguments are compared for semantic equivalence.</dd> 
<dt>durable</dt> 
<dd>If set when creating a new exchange, the exchange will be marked as durable. Durable exchanges remain active when a server restarts. Non-durable exchanges (transient exchanges) are purged if/when a server restarts.</dd> 
<dt>auto_delete</dt> 
<dd>If set, the exchange is deleted when all queues have finished using it.</dd> 
<dt>internal</dt> 
<dd>If set, the exchange may not be used directly by publishers, but only when bound to other exchanges. Internal exchanges are used to construct wiring that is not visible to applications.</dd>
</dl> <h3>declare_exchange_p</h3>
<p>Same as declare_exchange but auto-delivers method and returns a Mojo::Promise object.</p>

<pre>  $channel-&gt;declare_exchange_p(
    exchange =&gt; 'mojo',
    type =&gt; 'fanout',
    durable =&gt; 1,
    ...
  )-&gt;then(sub {
    say &quot;Exchange declared...&quot;;
  })-&gt;catch(sub {
    my $err = shift;
    warn &quot;Exchange declaration error: $err&quot;;
  })-&gt;wait;
</pre> <h3>delete_exchange</h3>
<pre>  $channel-&gt;delete_exchange(exchange =&gt; 'mojo')-&gt;deliver;
</pre>
<p>Delete an exchange.</p>
<p>This method deletes an exchange. When an exchange is deleted all queue bindings on the exchange are cancelled.</p>
<p>Following arguments are accepted:</p>
<dl> 
<dt>exchange</dt> 
<dd>Exchange name.</dd> 
<dt>if_unused</dt> 
<dd>If set, the server will only delete the exchange if it has no queue bindings. If the exchange has queue bindings the server does not delete it but raises a channel exception instead.</dd>
</dl> <h3>delete_exchange_p</h3>
<p>Same as delete_exchange but auto-delivers method and returns a Mojo::Promise object.</p>

<pre>  $channel-&gt;delete_exchange_p(
    exchange =&gt; 'mojo'
  )-&gt;then(sub {
    say &quot;Exchange deleted...&quot;;
  })-&gt;catch(sub {
    my $err = shift;
    warn &quot;Exchange removal error: $err&quot;;
  })-&gt;wait;
</pre> <h3>declare_queue</h3>
<pre>  my $queue = $channel-&gt;declare_queue(queue =&gt; 'mq', durable =&gt; 1)-&gt;deliver
</pre>
<p>Declare queue, create if needed.</p>
<p>This method creates or checks a queue. When creating a new queue the client can specify various properties that control the durability of the queue and its contents, and the level of sharing for the queue.</p>
<p>Following arguments are accepted:</p>
<dl> 
<dt>queue</dt> 
<dd>The queue name MAY be empty, in which case the server MUST create a new queue with a unique generated name and return this to the client in the Declare-Ok method.</dd> 
<dt>passive</dt> 
<dd>If set, the server will reply with Declare-Ok if the queue already exists with the same name, and raise an error if not. The client can use this to check whether a queue exists without modifying the server state. When set, all other method fields except name and no-wait are ignored. A declare with both passive and no-wait has no effect. Arguments are compared for semantic equivalence.</dd> 
<dt>durable</dt> 
<dd>If set when creating a new queue, the queue will be marked as durable. Durable queues remain active when a server restarts. Non-durable queues (transient queues) are purged if/when a server restarts. Note that durable queues do not necessarily hold persistent messages, although it does not make sense to send persistent messages to a transient queue.</dd> 
<dt>exclusive</dt> 
<dd>Exclusive queues may only be accessed by the current connection, and are deleted when that connection closes. Passive declaration of an exclusive queue by other connections are not allowed.</dd> 
<dt>auto_delete</dt> 
<dd>If set, the queue is deleted when all consumers have finished using it. The last consumer can be cancelled either explicitly or because its channel is closed. If there was no consumer ever on the queue, it won't be deleted. Applications can explicitly delete auto-delete queues using the Delete method as normal.</dd>
</dl> <h3>declare_queue_p</h3>
<p>Same as declare_queue but auto-delivers method and returns a Mojo::Promise object.</p>

<pre>  $channel-&gt;declare_queue_p(
    queue =&gt; 'mq',
    durable =&gt; 1
  )-&gt;then(sub {
    say &quot;Queue declared...&quot;;
  })-&gt;catch(sub {
    my $err = shift;
    warn &quot;Queue declaration error: $err&quot;;
  })-&gt;wait;
</pre> <h3>bind_queue</h3>
<pre>  $channel-&gt;bind_queue(
    exchange =&gt; 'mojo',
    queue =&gt; 'mq',
    routing_key =&gt; ''
  )-&gt;deliver;
</pre>
<p>Bind queue to an exchange.</p>
<p>This method binds a queue to an exchange. Until a queue is bound it will not receive any messages. In a classic messaging model, store-and-forward queues are bound to a direct exchange and subscription queues are bound to a topic exchange.</p>
<p>Following arguments are accepted:</p>
<dl> 
<dt>queue</dt> 
<dd>Specifies the name of the queue to bind.</dd> 
<dt>exchange</dt> 
<dd>Name of the exchange to bind to.</dd> 
<dt>routing_key</dt> 
<dd>Specifies the routing key for the binding. The routing key is used for routing messages depending on the exchange configuration. Not all exchanges use a routing key - refer to the specific exchange documentation. If the queue name is empty, the server uses the last queue declared on the channel. If the routing key is also empty, the server uses this queue name for the routing key as well. If the queue name is provided but the routing key is empty, the server does the binding with that empty routing key. The meaning of empty routing keys depends on the exchange implementation.</dd>
</dl> <h3>bind_queue_p</h3>
<p>Same as bind_queue but auto-delivers method and returns a Mojo::Promise object.</p>

<pre>  $channel-&gt;bind_queue_p(
    exchange =&gt; 'mojo',
    queue =&gt; 'mq',
    routing_key =&gt; ''
  )-&gt;then(sub {
    say &quot;Queue bound...&quot;;
  })-&gt;catch(sub {
    my $err = shift;
    warn &quot;Queue binding error: $err&quot;;
  })-&gt;wait;
</pre> <h3>unbind_queue</h3>
<pre>  $channel-&gt;unbind_queue(
    exchange =&gt; 'mojo',
    queue =&gt; 'mq',
    routing_key =&gt; ''
  )-&gt;deliver;
</pre>
<p>Unbind a queue from an exchange.</p>
<p>This method unbinds a queue from an exchange.</p>
<p>Following arguments are accepted:</p>
<dl> 
<dt>queue</dt> 
<dd>Specifies the name of the queue to unbind.</dd> 
<dt>exchange</dt> 
<dd>The name of the exchange to unbind from.</dd> 
<dt>routing_key</dt> 
<dd>Specifies the routing key of the binding to unbind.</dd>
</dl> <h3>unbind_queue_p</h3>
<p>Same as unbind_queue but auto-delivers method and returns a Mojo::Promise object.</p>

<pre>  $channel-&gt;unbind_queue_p(
    exchange =&gt; 'mojo',
    queue =&gt; 'mq',
    routing_key =&gt; ''
  )-&gt;then(sub {
    say &quot;Queue unbound...&quot;;
  })-&gt;catch(sub {
    my $err = shift;
    warn &quot;Queue unbinding error: $err&quot;;
  })-&gt;wait;
</pre> <h3>purge_queue</h3>
<pre>  $channel-&gt;purge_queue(queue =&gt; 'mq')-&gt;deliver;
</pre>
<p>Purge a queue.</p>
<p>This method removes all messages from a queue which are not awaiting acknowledgment.</p>
<p>Following arguments are accepted:</p>
<dl> 
<dt>queue</dt> 
<dd>Specifies the name of the queue to purge.</dd>
</dl> <h3>purge_queue_p</h3>
<p>Same as purge_queue but auto-delivers method and returns a Mojo::Promise object.</p>

<pre>  $channel-&gt;purge_queue_p(
    queue =&gt; 'mq',
  )-&gt;then(sub {
    say &quot;Queue purged...&quot;;
  })-&gt;catch(sub {
    my $err = shift;
    warn &quot;Queue purging error: $err&quot;;
  })-&gt;wait;
</pre> <h3>delete_queue</h3>
<pre>  $channel-&gt;delete_queue(queue =&gt; 'mq', if_empty =&gt; 1)-&gt;deliver;
</pre>
<p>Delete a queue.</p>
<p>This method deletes a queue. When a queue is deleted any pending messages are sent to a dead-letter queue if this is defined in the server configuration, and all consumers on the queue are cancelled.</p>
<p>Following arguments are accepted:</p>
<dl> 
<dt>queue</dt> 
<dd>Specifies the name of the queue to delete.</dd> 
<dt>if_unused</dt> 
<dd>If set, the server will only delete the queue if it has no consumers. If the queue has consumers the server does does not delete it but raises a channel exception instead.</dd> 
<dt>if_empty</dt> 
<dd>If set, the server will only delete the queue if it has no messages.</dd>
</dl> <h3>delete_queue_p</h3>
<p>Same as delete_queue but auto-delivers method and returns a Mojo::Promise object.</p>

<pre>  $channel-&gt;delete_queue_p(
    queue =&gt; 'mq',
    if_empty =&gt; 1
  )-&gt;then(sub {
    say &quot;Queue removed...&quot;;
  })-&gt;catch(sub {
    my $err = shift;
    warn &quot;Queue removal error: $err&quot;;
  })-&gt;wait;
</pre> <h3>publish</h3>
<pre>  my $message = $channel-&gt;publish(
    exchange    =&gt; 'mojo',
    routing_key =&gt; 'mq',
    body        =&gt; 'simple text body',
  );
  $message-&gt;deliver();
</pre>
<p>Publish a message.</p>
<p>This method publishes a message to a specific exchange. The message will be routed to queues as defined by the exchange configuration and distributed to any active consumers when the transaction, if any, is committed.</p>
<p>Following arguments are accepted:</p>
<dl> 
<dt>exchange</dt> 
<dd>Specifies the name of the exchange to publish to. The exchange name can be empty, meaning the default exchange. If the exchange name is specified, and that exchange does not exist, the server will raise a channel exception.</dd> 
<dt>routing_key</dt> 
<dd>Specifies the routing key for the message. The routing key is used for routing messages depending on the exchange configuration.</dd> 
<dt>mandatory</dt> 
<dd>This flag tells the server how to react if the message cannot be routed to a queue. If this flag is set, the server will return an unroutable message with a Return method. If this flag is zero, the server silently drops the message. <p>All rejections are emitted as &quot;reject&quot; event.</p>  <pre>  $message-&gt;on(reject =&gt; sub {
    my $message = shift;
    my $frame = shift;
    my $method_frame = $frame-&gt;method_frame;
    my $reply_code = $method_frame-&gt;reply_code;
    my $reply_text = $method_frame-&gt;reply_text;
  });
    </pre> </dd> 
<dt>immediate</dt> 
<dd>This flag tells the server how to react if the message cannot be routed to a queue consumer immediately. If this flag is set, the server will return an undeliverable message with a Return method. If this flag is zero, the server will queue the message, but with no guarantee that it will ever be consumed. <p>As said above, all rejections are emitted as &quot;reject&quot; event.</p>  <pre>  $message-&gt;on(reject =&gt; sub { ... });
    </pre> </dd>
</dl> <h3>consume</h3>
<pre>  my $consumer = $channel-&gt;consume(queue =&gt; 'mq');
  $consumer-&gt;on(message =&gt; sub { ... });
  $consumer-&gt;deliver;
</pre>
<p>This method asks the server to start a &quot;consumer&quot;, which is a transient request for messages from a specific queue. Consumers last as long as the channel they were declared on, or until the client cancels them.</p>
<p>Following arguments are accepted:</p>
<dl> 
<dt>queue</dt> 
<dd>Specifies the name of the queue to consume from.</dd> 
<dt>consumer_tag</dt> 
<dd>Specifies the identifier for the consumer. The consumer tag is local to a channel, so two clients can use the same consumer tags. If this field is empty the server will generate a unique tag.  <pre>  $consumer-&gt;on(success =&gt; sub {
    my $consumer = shift;
    my $frame = shift;
    my $consumer_tag = $frame-&gt;method_frame-&gt;consumer_tag;
  });
    </pre> </dd> 
<dt>no_local (not implemented in RabbitMQ!)</dt> 
<dd>If the no-local field is set the server will not send messages to the connection that published them. <p>See RabbitMQ Compatibility and Conformance &lt;https://www.rabbitmq.com/specification.html&gt;</p> </dd> 
<dt>no_ack</dt> 
<dd>If this field is set the server does not expect acknowledgements for messages. That is, when a message is delivered to the client the server assumes the delivery will succeed and immediately dequeues it. This functionality may increase performance but at the cost of reliability. Messages can get lost if a client dies before they are delivered to the application.</dd> 
<dt>exclusive</dt> 
<dd>Request exclusive consumer access, meaning only this consumer can access the queue.</dd>
</dl> <h3>cancel</h3>
<pre>  $channel-&gt;cancel(consumer_tag =&gt; 'amq.ctag....')-&gt;deliver;
</pre>
<p>End a queue consumer.</p>
<p>This method cancels a consumer. This does not affect already delivered messages, but it does mean the server will not send any more messages for that consumer. The client may receive an arbitrary number of messages in between sending the cancel method and receiving the cancel-ok reply.</p>
<p>Following arguments are accepted:</p>
<dl> 
<dt>consumer_tag</dt> 
<dd>Holds the consumer tag specified by the client or provided by the server.</dd>
</dl> <h3>get</h3>
<pre>  my $get = $channel-&gt;get(queue =&gt; 'mq')
  $get-&gt;deliver;
</pre>
<p>Direct access to a queue.</p>
<p>This method provides a direct access to the messages in a queue using a synchronous dialogue that is designed for specific types of application where synchronous functionality is more important than performance.</p>
<p>This is simple event emitter to which you have to subscribe. It can emit:</p>
<dl> 
<dt>message</dt> 
<dd>Provide client with a message. <p>This method delivers a message to the client following a get method. A message delivered by 'get-ok' must be acknowledged unless the no-ack option was set in the get method.</p> <p>You can access all get-ok reply parameters as below:</p>  <pre>  $get-&gt;on(message =&gt; sub {
    my $get = shift;
    my $get_ok = shift;
    my $message = shift;
    say &quot;Still got: &quot; . $get_ok-&gt;method_frame-&gt;message_count;
  });
    </pre> </dd> 
<dt>empty</dt> 
<dd>Indicate no messages available. <p>This method tells the client that the queue has no messages available for the client.</p> </dd>
</dl>
<p>Following arguments are accepted:</p>
<dl> 
<dt>queue</dt> 
<dd>Specifies the name of the queue to get a message from.</dd> 
<dt>no_ack</dt> 
<dd>If this field is set the server does not expect acknowledgements for messages. That is, when a message is delivered to the client the server assumes the delivery will succeed and immediately dequeues it. This functionality may increase performance but at the cost of reliability. Messages can get lost if a client dies before they are delivered to the application.</dd>
</dl> <h3>ack</h3>
<pre>  $channel-&gt;ack(delivery_tag =&gt; 1);
</pre>
<p>Acknowledge one or more messages.</p>
<p>When sent by the client, this method acknowledges one or more messages delivered via the Deliver or Get-Ok methods. When sent by server, this method acknowledges one or more messages published with the Publish method on a channel in confirm mode. The acknowledgement can be for a single message or a set of messages up to and including a specific message.</p>
<p>Following arguments are accepted:</p>
<dl> 
<dt>delivery_tag</dt> 
<dd>Server assigned delivery tag that was received with a message.</dd> 
<dt>multiple</dt> 
<dd>If set to 1, the delivery tag is treated as &quot;up to and including&quot;, so that multiple messages can be acknowledged with a single method. If set to zero, the delivery tag refers to a single message. If the multiple field is 1, and the delivery tag is zero, this indicates acknowledgement of all outstanding messages.</dd>
</dl> <h3>qos</h3>
<pre>  $channel-&gt;qos(prefetch_count =&gt; 1)-&gt;deliver;
</pre>
<p>Sets specified Quality of Service to channel, or entire connection. Accepts following arguments:</p>
<dl> 
<dt>prefetch_size</dt> 
<dd>Prefetch window size in octets.</dd> 
<dt>prefetch_count</dt> 
<dd>Prefetch window in complete messages.</dd> 
<dt>global</dt> 
<dd>If set all settings will be applied connection wide.</dd>
</dl> <h3>recover</h3>
<pre>  $channel-&gt;recover(requeue =&gt; 0)-&gt;deliver;
</pre>
<p>Redeliver unacknowledged messages.</p>
<p>This method asks the server to redeliver all unacknowledged messages on a specified channel. Zero or more messages may be redelivered.</p>
<dl> 
<dt>requeue</dt> 
<dd>If this field is zero, the message will be redelivered to the original recipient. If this bit is 1, the server will attempt to requeue the message, potentially then delivering it to an alternative subscriber.</dd>
</dl> <h3>reject</h3>
<pre>  $channel-&gt;reject(delivery_tag =&gt; 1, requeue =&gt; 0)-&gt;deliver;
</pre>
<p>Reject an incoming message.</p>
<p>This method allows a client to reject a message. It can be used to interrupt and cancel large incoming messages, or return untreatable messages to their original queue.</p>
<p>Following arguments are accepted:</p>
<dl> 
<dt>delivery_tag</dt> 
<dd>Server assigned delivery tag that was received with a message.</dd> 
<dt>requeue</dt> 
<dd>If requeue is true, the server will attempt to requeue the message. If requeue is false or the requeue attempt fails the messages are discarded or dead-lettered.</dd>
</dl> <h3>select_tx</h3>
<p>Work with transactions.</p>
<p>The Tx class allows publish and ack operations to be batched into atomic units of work. The intention is that all publish and ack requests issued within a transaction will complete successfully or none of them will. Servers SHOULD implement atomic transactions at least where all publish or ack requests affect a single queue. Transactions that cover multiple queues may be non-atomic, given that queues can be created and destroyed asynchronously, and such events do not form part of any transaction. Further, the behaviour of transactions with respect to the immediate and mandatory flags on Basic.Publish methods is not defined.</p>

<pre>  $channel-&gt;select_tx()-&gt;deliver;
</pre>
<p>Select standard transaction mode.</p>
<p>This method sets the channel to use standard transactions. The client must use this method at least once on a channel before using the Commit or Rollback methods.</p> <h3>commit_tx</h3>
<pre>  $channel-&gt;commit_tx()-&gt;deliver;
</pre>
<p>Commit the current transaction.</p>
<p>This method commits all message publications and acknowledgments performed in the current transaction. A new transaction starts immediately after a commit.</p> <h3>rollback_tx</h3>
<pre>  $channel-&gt;rollback_tx()-&gt;deliver;
</pre>
<p>Abandon the current transaction.</p>
<p>This method abandons all message publications and acknowledgments performed in the current transaction. A new transaction starts immediately after a rollback. Note that unacked messages will not be automatically redelivered by rollback; if that is required an explicit recover call should be issued.</p> <h2>SEE ALSO</h2>
<p>Mojo::RabbitMQ::Client, Mojo::RabbitMQ::Client::Method, Net::AMQP::Protocol::v0_8</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2015-2017, Sebastian Podjasek and others</p>
<p>Based on AnyEvent::RabbitMQ - Copyright (C) 2010 Masahito Ikuta, maintained by &quot;bobtfish@bobtfish.net&quot;</p>
<p>This program is free software, you can redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p>
