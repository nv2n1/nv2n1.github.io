---
title: "Mojo::RabbitMQ::Client::Consumer(3)"
name: "mojo-rabbitmq-client-consumer"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-rabbitmq-client-consumer/"
description: "Mojo::RabbitMQ::Client::Consumer – simple Mojo::RabbitMQ::Client based consumer"
---

<p>Mojo::RabbitMQ::Client::Consumer – simple Mojo::RabbitMQ::Client based consumer</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::RabbitMQ::Client::Consumer;
  my $consumer = Mojo::RabbitMQ::Consumer-&gt;new(
    url      =&gt; 'amqp://guest:guest@127.0.0.1:5672/?exchange=mojo&amp;queue=mojo',
    defaults =&gt; {
      qos      =&gt; {prefetch_count =&gt; 1},
      queue    =&gt; {durable        =&gt; 1},
      consumer =&gt; {no_ack         =&gt; 0},
    }
  );
  $consumer-&gt;catch(sub { die "Some error caught in Consumer" } );
  $consumer-&gt;on('success' =&gt; sub { say "Consumer ready" });
  $consumer-&gt;on(
    'message' =&gt; sub {
      my ($consumer, $message) = @_;
      $consumer-&gt;channel-&gt;ack($message)-&gt;deliver;
    }
  );
  $consumer-&gt;consume_p-&gt;wait;
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;</code></pre> <h2>EVENTS</h2>
<p>Mojo::RabbitMQ::Client::Consumer inherits all events from Mojo::EventEmitter and can emit the following new ones.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::RabbitMQ::Client::Consumer has following attributes.</p> <h2>METHODS</h2>
<p>Mojo::RabbitMQ::Client::Consumer inherits all methods from Mojo::EventEmitter and implements the following new ones.</p> <h2>SEE ALSO</h2>
<p>Mojo::RabbitMQ::Client</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2015-2017, Sebastian Podjasek and others</p>
<p>This program is free software, you can redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p>
