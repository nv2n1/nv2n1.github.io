---
title: "Message::Passing::Output::AMQP(3)"
name: "message-passing-output-amqp"
section: "3"
letter: "m"
url: "/docs/linux/man/3-message-passing-output-amqp/"
description: "Message::Passing::Output::AMQP – output messages to AMQP."
---

<p>Message::Passing::Output::AMQP – output messages to AMQP.</p> <h2>SYNOPSIS</h2>
<pre><code>    message-pass --input STDIN --output AMQP --output_options '{"exchange_name":"test","hostname":"127.0.0.1","username":"guest","password":"guest"}'</code></pre><h2>DESCRIPTION</h2>
<p>A Message::Passing AnyEvent::RabbitMQ output class.</p>
<p>Can be used as part of a chain of classes with the message-pass utility, or directly as a logger in normal perl applications.</p> <h2>ATTRIBUTES</h2> <h3>routing_key</h3>
<p>The routing key for all messages, defaults to ''.</p> <h3>header_cb</h3>
<p>Optional callback function which gets passed the message before it is serialized using &quot;serialize_cb&quot;. Should return a hashref which gets passed to publish( header =&gt; ).</p>
<p>NOTE: if you want to set the message headers (note the s) you have to pass them inside headers, e.g.:</p>

<pre>  {
      content_type =&gt; 'application/json',
      headers =&gt; {
          key =&gt; 'value',
      }
  }
</pre> <h3>serialize_cb</h3>
<p>Optional callback function which gets passed the message and should return a scalar. This is useful when passing structured messages e.g. hashrefs or objects where some attributes should be accessible for the &quot;header_cb&quot; function. If the serialization happens before using a Message::Passing::Role::Filter it would require to deserialize it again in header_cb. To use a Message::Passing filter you can instantiate it and pass it's filter function to serialize_cb:</p>

<pre>  my $filter = Message::Passing::Filter::Encoder::JSON-&gt;new(output_to =&gt; undef);
  ...
  {
      serialize_cb =&gt; sub { $filter-&gt;filter(shift) },
  }
</pre> <h2>METHODS</h2> <h3>consume</h3>
<p>Sends a message.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Message::Passing::AMQP</dt> 
 
<dt>Message::Passing::Input::AMQP</dt> 
 
<dt>Message::Passing</dt> 
 
<dt>AMQP</dt> 
 
<dt>&lt;http://www.zeromq.org/&gt;</dt> 

</dl> <h2>AUTHOR, COPYRIGHT AND LICENSE</h2>
<p>See Message::Passing::AMQP.</p>
