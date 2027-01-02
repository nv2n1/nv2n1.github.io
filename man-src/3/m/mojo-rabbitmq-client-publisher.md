---
title: "Mojo::RabbitMQ::Client::Publisher(3)"
name: "mojo-rabbitmq-client-publisher"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-rabbitmq-client-publisher/"
description: "Mojo::RabbitMQ::Client::Publisher – simple Mojo::RabbitMQ::Client based publisher"
---

<p>Mojo::RabbitMQ::Client::Publisher – simple Mojo::RabbitMQ::Client based publisher</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::RabbitMQ::Client::Publisher;
  my $publisher = Mojo::RabbitMQ::Client::Publisher-&gt;new(
    url =&gt; 'amqp://guest:guest@127.0.0.1:5672/?exchange=mojo&amp;routing_key=mojo'
  );
  $publisher-&gt;publish_p(
    {encode =&gt; { to =&gt; 'json'}},
    routing_key =&gt; 'mojo_mq'
  )-&gt;then(sub {
    say "Message published";
  })-&gt;catch(sub {
    die "Publishing failed"
  })-&gt;wait;</code></pre> <h2>ATTRIBUTES</h2>
<p>Mojo::RabbitMQ::Client::Publisher has following attributes.</p> <h3>url</h3>
<p>Sets all connection parameters in one string, according to specification from &lt;https://www.rabbitmq.com/uri-spec.html&gt;.</p>
<p>For detailed description please see Mojo::RabbitMQ::Client#url.</p> <h2>METHODS</h2>
<p>Mojo::RabbitMQ::Client::Publisher implements only single method.</p> <h3>publish_p</h3>
<pre>  $publisher-&gt;publish_p('simple plain text body');
  $publisher-&gt;publish_p({ some =&gt; 'json' });
  $publisher-&gt;publish_p($body, { header =&gt; 'content' }, routing_key =&gt; 'mojo', mandatory =&gt; 1);
</pre>
<p>Method signature</p>

<pre>  publish_p($body!, \%headers?, *@params)
</pre>
<dl> 
<dt>body</dt> 
<dd>First argument is mandatory body content of published message. Any reference passed here will be encoded as JSON and accordingly &quot;content_type&quot; header will be set to &quot;application/json&quot;.</dd> 
<dt>headers</dt> 
<dd>If second argument is a HASHREF it will be merged to message headers.</dd> 
<dt>params</dt> 
<dd>Any other arguments will be considered key/value pairs and passed to the Client's publish method as arguments overriding everything besides body argument. <p>So this:</p>  <pre>  $publisher-&gt;publish({ json =&gt; 'object' }, { header =&gt; 'content' });
    </pre> <p>is similar to this:</p>  <pre>  $publisher-&gt;publish({ json =&gt; 'object' }, header =&gt; { header =&gt; 'content' });
    </pre> <p>But beware - headers passed as a HASHREF get merged into the header constructed by the Publisher, but params override values; so if you pass &quot;header&quot; as a param like this, it will override the header constructed by the Publisher, and the message will lack the &quot;content_type&quot; header, even though you passed a reference as the body argument! With the first example, the &quot;content_type&quot; header would be included.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Mojo::RabbitMQ::Client</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2015-2017, Sebastian Podjasek and others</p>
<p>This program is free software, you can redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p>
