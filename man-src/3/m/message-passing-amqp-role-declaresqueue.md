---
title: "Message::Passing::AMQP::Role::DeclaresQueue(3)"
name: "message-passing-amqp-role-declaresqueue"
section: "3"
letter: "m"
url: "/docs/linux/man/3-message-passing-amqp-role-declaresqueue/"
description: "Message::Passing::AMQP::Role::DeclaresQueue – Role for instances which have an AMQP queue."
---

<p>Message::Passing::AMQP::Role::DeclaresQueue – Role for instances which have an AMQP queue.</p> <h2>ATTRIBUTES</h2> <h3>queue_name</h3>
<p>Defines the queue name, defaults to the name returned by the server.</p>
<p>The server may place restrictions on queue names it generates that make them unsuitable in scenarios involving server restarts.</p>
<p>Recommend explicitly defining the queue name in those cases.</p> <h3>queue_durable</h3>
<p>Defines if the queue is durable, defaults to true.</p> <h3>queue_exclusive</h3>
<p>Defines if the queue is exclusive, defaults to false.</p> <h3>queue_arguments</h3>
<p>Defines queue arguments, defaults to an empty hashref.</p> <h3>queue_auto_delete</h3>
<p>If true, the queue is flagged as auto-delete, defaults to false.</p> <h2>AUTHOR, COPYRIGHT AND LICENSE</h2>
<p>See Message::Passing::AMQP.</p>
