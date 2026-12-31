---

title: "amqp-consume(1)"
name: "amqp-consume"
section: "1"
letter: "a"
url: "/docs/linux/man/1-amqp-consume/"
description: "amqp-consume – Consume messages from a queue on an AMQP server"
---

<p>amqp-consume – Consume messages from a queue on an AMQP server</p> <h2>SYNOPSIS</h2>
<pre><code>amqp-consume [OPTION...] {command} [args...]</code></pre><h2>DESCRIPTION</h2>
<p><b>amqp-consume</b> consumes messages from a queue on an AMQP server. For each message that arrives, a receiving command is run, with the message body supplied to it on standard input.</p>
<p><b>amqp-consume</b> can consume from an existing queue, or it can create a new queue. It can optionally bind the queue to an existing exchange.</p>
<p>By default, messages will be consumed with explicit acknowledgements. A message will only be acknowledged if the receiving command exits successfully (i.e. with an exit code of zero). The AMQP “no ack” mode (a.k.a. auto-ack mode) can be enable with the <b>-A</b> option.</p> <h2>OPTIONS</h2>
<p><b>-q</b>, <b>--queue</b>=<i>queue name</i></p>
<p>The name of the queue to consume messages from.</p><p>If the <b>--queue</b> option is omitted, the AMQP server will assign a unique name to the queue, and that server-assigned name will be dixsplayed on stderr; this case implies that an exclusive queue should be declared.</p> <p><b>-e</b>, <b>--exchange</b>=<i>exchange name</i></p>
<p>Specifies that an exclusive queue should be declared, and bound to the given exchange. The specified exchange should already exist unless the <b>--exchange-type</b> option is used to request the creation of an exchange.</p>
<p><b>-r</b>, <b>--routing-key</b>=<i>routing key</i></p>
<p>The routing key for binding. If omitted, an empty routing key is assumed.</p>
<p><b>-d</b>, <b>--declare</b></p>
<p>Forces an exclusive queue to be declared, even when it otherwise would not be. That is, when a queue name is specified with the <b>--queue</b> option, but no binding to an exchange is requested with the <b>--exchange</b> option. Note: this option is deprecated and may be removed in a future version, use the <b>--exclusive</b> option to explicitly declare an exclusive queue.</p>
<p><b>-x</b>, <b>--exclusive</b></p>
<p>Declared queues are non-exclusive by default, this option forces declaration of exclusive queues.</p>
<p><b>-A</b>, <b>--no-ack</b>=<i>routing key</i></p>
<p>Enable “no ack” mode: The AMQP server will unconditionally acknowledge each message that is delivered, regardless of whether the target command exits successfully or not.</p>
<p><b>-c</b>, <b>--count</b>=<i>limit</i></p>
<p>Stop consuming after the given number of messages have been received.</p>
<p><b>-p</b>, <b>--prefetch-count</b>=<i>limit</i></p>
<p>Request the server to only send <i>limit</i> messages at a time.</p><p>If any value was passed to <b>--count</b>, the value passed to <b>--prefetch-count</b> should be smaller than that, or otherwise it will be ignored.</p>
<p>If <b>-A</b>/<b>--no-ack</b> is passed, this option has no effect.</p> <h2>EXAMPLES</h2>
<p>Consume messages from an existing queue “myqueue”, and output the message bodies on standard output via <b>cat</b>:</p>  <pre>$ <b>amqp-consume -q myqueue cat</b></pre> <p>Bind a new exclusive queue to an exchange “myexch”, and send each message body to the script myscript, automatically acknowledging them on the server:</p>  <pre>$ <b>amqp-consume -A -e myexch ./myscript</b></pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-librabbitmq-tools/">librabbitmq-tools</a></b>(7) describes connection-related options common to all the RabbitMQ C Client tools.</p> <h2>AUTHOR</h2>
<p><b>The RabbitMQ Team &lt;</b><b></b><b>&lt;info@rabbitmq.com&gt;</b><b>&gt;</b></p>
