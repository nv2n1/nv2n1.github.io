---

title: "amqp-get(1)"
name: "amqp-get"
section: "1"
letter: "a"
url: "/docs/linux/man/1-amqp-get/"
description: "amqp-get – Get a message from a queue on an AMQP server"
---

<p>amqp-get – Get a message from a queue on an AMQP server</p> <h2>SYNOPSIS</h2>
<pre><code>amqp-get [OPTION...] {-q queue name}</code></pre><h2>DESCRIPTION</h2>
<p><b>amqp-get</b> attempts to consume a single message from a queue on an AMQP server, and exits. Unless the queue was empty, the body of the resulting message is sent to standard output.</p> <h2>OPTIONS</h2>
<p><b>-q</b>, <b>--queue</b>=<i>queue name</i></p>
<p>The name of the queue to consume messages from.</p> <h2>EXIT STATUS</h2>
<p>If the queue is not empty, and a message is successfully retrieved, the exit status is 0. If an error occurs, the exit status is 1. If the queue is found to be empty, the exit status is 2.</p> <h2>EXAMPLES</h2>
<p>Get a message from the queue “myqueue”, and display its body on standard output:</p>  <pre>$ <b>amqp-get -q myqueue</b></pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-librabbitmq-tools/">librabbitmq-tools</a></b>(7) describes connection-related options common to all the RabbitMQ C Client tools.</p> <h2>AUTHOR</h2>
<p><b>The RabbitMQ Team &lt;</b><b></b><b>&lt;info@rabbitmq.com&gt;</b><b>&gt;</b></p>
