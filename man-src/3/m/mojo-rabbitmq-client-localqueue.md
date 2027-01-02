---
title: "Mojo::RabbitMQ::Client::LocalQueue(3)"
name: "mojo-rabbitmq-client-localqueue"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-rabbitmq-client-localqueue/"
description: "Mojo::RabbitMQ::Client::LocalQueue – Callback queue"
---

<p>Mojo::RabbitMQ::Client::LocalQueue – Callback queue</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::RabbitMQ::Client::LocalQueue
  my $queue = Mojo::RabbitMQ::Client::LocalQueue-&gt;new();
  # Register callback when content appears
  $queue-&gt;get(sub { say "got expected content: " . $_[0] });
  # Push some content to consume
  $queue-&gt;push("It Works!");
  # This prints:
  # got expected content: It Works!</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::RabbitMQ::Client::LocalQueue is a queue for callbacks expecting some content to be received.</p> <h2>METHODS</h2>
<p>Mojo::RabbitMQ::Client::LocalQueue implements following methods:</p> <h3>get</h3>
<pre>  $queue-&gt;get(sub { process_message($_[0]) })
</pre>
<p>Registers a callback which is executed when new message is pushed to queue.</p> <h3>push</h3>
<pre>  $queue-&gt;push(&quot;Some content&quot;);
  $queue-&gt;push({objects =&gt; 'are also welcome});
</pre>
<p>Pushes content to queue and also drains all declared callbacks.</p> <h2>SEE ALSO</h2>
<p>Mojo::RabbitMQ::Client, Mojo::RabbitMQ::Client::Channel</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2015-2017, Sebastian Podjasek and others</p>
<p>Based on AnyEvent::RabbitMQ::LocalQueue - Copyright (C) 2010 Masahito Ikuta, maintained by &quot;bobtfish@bobtfish.net&quot;</p>
<p>This program is free software, you can redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p>
