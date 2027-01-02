---
title: "Message::Passing::AMQP(3)"
name: "message-passing-amqp"
section: "3"
letter: "m"
url: "/docs/linux/man/3-message-passing-amqp/"
description: "Message::Passing::AMQP – input and output message-pass messages via AMQP."
---

<p>Message::Passing::AMQP – input and output message-pass messages via AMQP.</p> <h2>SYNOPSIS</h2>
<pre><code>    # Terminal 1:
    $ message-pass --input STDIN --output AMQP --output_options '{"exchange_name":"test","hostname":"127.0.0.1","username":"guest","password":"guest"}'
    {"data":{"some":"data"},"@metadata":"value"}
    # Terminal 2:
    $ message-pass --output STDOUT --input AMQP --input_options '{"queue_name":"test","exchange_name":"test","hostname":"127.0.0.1","username":"guest","password":"guest"}'
    {"data":{"some":"data"},"@metadata":"value"}</code></pre><h2>DESCRIPTION</h2>
<p>An AMQP adaptor for Message::Passing for speaking to AMQP servers, for example RabbitMQ &lt;http://www.rabbitmq.com/&gt; or QPID.</p> <h2>PROTOCOL VERSION</h2>
<p>This adaptor supports all versions of the AMQP protocol supported by AnyEvent::RabbitMQ.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Message::Passing::Output::AMQP</dt> 
 
<dt>Message::Passing::Input::AMQP</dt> 
 
<dt>Message::Passing</dt> 
 
<dt>AnyEvent::RabbitMQ</dt> 

</dl> <h2>AUTHOR</h2>
<p>Tomas (t0m) Doran &lt;bobtfish@bobtfish.net&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright The above mentioned AUTHOR 2012.</p> <h2>LICENSE</h2>
<p>GNU Library General Public License, Version 2.1</p>
