---

title: "amqp-delete-queue(1)"
name: "amqp-delete-queue"
section: "1"
letter: "a"
url: "/docs/linux/man/1-amqp-delete-queue/"
description: "amqp-delete-queue – Delete a queue from an AMQP server"
---

<p>amqp-delete-queue – Delete a queue from an AMQP server</p> <h2>SYNOPSIS</h2>
<pre><code>amqp-delete-queue [OPTION...] {-q queue name}</code></pre><h2>DESCRIPTION</h2>
<p><b>amqp-delete-queue</b> deletes a queue from an AMQP server, and exits after printing to standard output the number of messages that were in the queue at the time of its deletion.</p> <h2>OPTIONS</h2>
<p><b>-q</b>, <b>--queue</b>=<i>queue name</i></p>
<p>The name of the queue to delete.</p> <h2>EXIT STATUS</h2>
<p>If the queue was successfully deleted, the exit status is 0. If an error occurs, the exit status is 1.</p> <h2>EXAMPLES</h2>
<p>Delete the queue “myqueue” at a moment when it has 123 messages waiting on it:</p>  <pre>$ <b>amqp-delete-queue -q myqueue</b>
123</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-librabbitmq-tools/">librabbitmq-tools</a></b>(7) describes connection-related options common to all the RabbitMQ C Client tools.</p> <h2>AUTHOR</h2>
<p><b>The RabbitMQ Team &lt;</b><b></b><b>&lt;info@rabbitmq.com&gt;</b><b>&gt;</b></p>
