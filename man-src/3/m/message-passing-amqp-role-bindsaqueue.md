---
title: "Message::Passing::AMQP::Role::BindsAQueue(3)"
name: "message-passing-amqp-role-bindsaqueue"
section: "3"
letter: "m"
url: "/docs/linux/man/3-message-passing-amqp-role-bindsaqueue/"
description: "Message::Passing::AMQP::Role::BindsAQueue"
---

<p>Message::Passing::AMQP::Role::BindsAQueue</p> <h2>DESCRIPTION</h2>
<p>Role for components which cause a single queue to be bound to a single exchange with a single routing key.</p> <h2>ATTRIBUTES</h2> <h3>bind_arguments</h3>
<p>Gets passed to Message::Passing::AMQP::ConnectionManager, defaults to false.</p> <h3>bind_routing_key</h3>
<p>Defaults to &quot;#&quot;, which matches any routing key.</p> <h2>CONSUMES</h2>
<dl> 
<dt>Message::Passing::AMQP::Role::BindsQueues</dt> 
 
<dt>Message::Passing::AMQP::Role::DeclaresExchange</dt> 
 
<dt>Message::Passing::AMQP::Role::DeclaresQueue</dt> 

</dl>
