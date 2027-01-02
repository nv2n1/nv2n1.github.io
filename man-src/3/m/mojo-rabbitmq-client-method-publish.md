---
title: "Mojo::RabbitMQ::Client::Method::Publish(3)"
name: "mojo-rabbitmq-client-method-publish"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-rabbitmq-client-method-publish/"
description: "Mojo::RabbitMQ::Client::Method::Publish – single class to do all of AMQP Publish method magic"
---

<p>Mojo::RabbitMQ::Client::Method::Publish – single class to do all of AMQP Publish method magic</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::RabbitMQ::Client::Method::Publish;
  my $method = Mojo::RabbitMQ::Client::Method::Publish-&gt;new(
    client =&gt; $client,
    channel =&gt; $channel
  )-&gt;setup(
    exchange    =&gt; 'mojo',
    routing_key =&gt; '',
    header      =&gt; {}
    body        =&gt; 'mojo',
    mandatory   =&gt; 0,
    immediate   =&gt; 0,
  )-&gt;deliver();</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::RabbitMQ::Client::Method::Publish is a special class to implement AMQP message publish workflow.</p> <h2>EVENTS</h2>
<p>Mojo::RabbitMQ::Client::Method::Publish inherits all events from Mojo::RabbitMQ::Client::Method.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::RabbitMQ:Client:::Method::Publish inherits all attributes from Mojo::RabbitMQ::Client::Method.</p> <h2>METHODS</h2>
<p>Mojo::RabbitMQ::Client::Method::Publish inherits all methods from Mojo::RabbitMQ::Client::Method with following changes.</p> <h3>setup</h3>
<pre>  $method = $method-&gt;setup($arguments);
</pre>
<p>Only accepts common arguments for message publish chain. Which is:</p>
<dl> 
<dt>Frame::Method</dt> 

</dl> <dl> 
<dt>Basic::Publish</dt> 

</dl> <ul> <li>exchange</li> <li>routing_key</li> <li>mandatory</li> <li>immediate</li>
</ul>  
<dl> 
<dt>Frame::Header</dt> 

</dl> <dl> 
<dt>Basic::ContentHeader</dt> 

</dl> <ul> <li>header</li> <li>weight</li>
</ul>  
<dl> 
<dt>Frame::Body</dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>body (as payload)</dd>
</dl>  <h2>SEE ALSO</h2>
<p>Mojo::RabbitMQ::Client::Method, Mojo::RabbitMQ::Client::Channel, Mojo::RabbitMQ::Client</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2015-2017, Sebastian Podjasek and others</p>
<p>Based on AnyEvent::RabbitMQ - Copyright (C) 2010 Masahito Ikuta, maintained by &quot;bobtfish@bobtfish.net&quot;</p>
<p>This program is free software, you can redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p>
