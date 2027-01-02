---
title: "Mojo::RabbitMQ::Client::Method(3)"
name: "mojo-rabbitmq-client-method"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-rabbitmq-client-method/"
description: "Mojo::RabbitMQ::Client::Method – it's a generic class for all AMQP method calls"
---

<p>Mojo::RabbitMQ::Client::Method – it's a generic class for all AMQP method calls</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::RabbitMQ::Client::Method;
  my $method = Mojo::RabbitMQ::Client::Method-&gt;new(
    client =&gt; $client,
    channel =&gt; $channel
  )-&gt;setup(
    'Basic::Consume' =&gt; {
      ...
    },
    ['Basic::ConsumeOk', ...]
  );
  # Watch for errors
  $method-&gt;on(error =&gt; sub { warn "Error in reception: " . $_[1] });
  # Send this frame to AMQP
  $method-&gt;deliver;</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::RabbitMQ::Client::Method is general class for every AMQP method call.</p> <h2>EVENTS</h2>
<p>Mojo::RabbitMQ::Client::Method inherits all events from Mojo::EventEmitter and can emit the following new ones.</p> <h3>success</h3>
<pre>  $method-&gt;on(success =&gt; sub {
    my ($method, $frame) = @_;
    ...
  });
</pre>
<p>Emitted when one of expected replies is received.</p> <h3>message</h3>
<p>Can be emitted by consumption &amp; get methods.</p> <h3>empty</h3>
<p>Can be emitted by get method, when no messages are available on queue.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::RabbitMQ::Client::Method has following attributes.</p> <h3>is_sent</h3>
<pre>  $method-&gt;is_sent ? &quot;Method was sent&quot; : &quot;Method is still pending delivery&quot;;
</pre> <h3>client</h3>
<pre>  my $client = $method-&gt;client;
  $method-&gt;client($client);
</pre> <h3>name</h3>
<pre>  my $name = $method-&gt;name;
  $method-&gt;name('Basic::Get');
</pre> <h3>arguments</h3>
<pre>  my $arguments = $method-&gt;arguments;
  $method-&gt;arguments({no_ack =&gt; 1, ticket =&gt; 0, queue =&gt; 'amq.queue'});
</pre> <h3>expect</h3>
<pre>  my $expectations = $method-&gt;expect;
  $method-&gt;expect([qw(Basic::GetOk Basic::GetEmpty)]);
</pre> <h2>METHODS</h2>
<p>Mojo::RabbitMQ::Client::Method inherits all methods from Mojo::EventEmitter and implements the following new ones.</p> <h3>setup</h3>
<pre>  $method = $method-&gt;setup($name, $arguments, $expectations);
</pre>
<p>Sets AMQP method name, its arguments and expected replies.</p> <h3>deliver</h3>
<pre>  my $status = $method-&gt;deliver();
  This delivers AMQP method call to server. Returns C&lt;&lt;false&gt;&gt; when channel is not open, C&lt;&lt;true&gt;&gt; otherwise.
  On successful delivery-&gt;reply cycle emits C&lt;&lt;success&gt;&gt; event.
  C&lt;&lt;error&gt;&gt; is emitted when none of expected replies are received.
</pre> <h2>SEE ALSO</h2>
<p>Mojo::RabbitMQ::Client::Channel, Mojo::RabbitMQ::Client</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2015-2017, Sebastian Podjasek and others</p>
<p>Based on AnyEvent::RabbitMQ - Copyright (C) 2010 Masahito Ikuta, maintained by &quot;bobtfish@bobtfish.net&quot;</p>
<p>This program is free software, you can redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p>
