---

title: "amqp-publish(1)"
name: "amqp-publish"
section: "1"
letter: "a"
url: "/docs/linux/man/1-amqp-publish/"
description: "amqp-publish – Publish a message on an AMQP server"
---

<p>amqp-publish – Publish a message on an AMQP server</p> <h2>SYNOPSIS</h2>
<pre><code>amqp-publish [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p>Publishes a message to an exchange on an AMQP server. Options allow the various properties of the message and parameters of the AMQP <b>basic.publish</b> method to be specified.</p>
<p>By default, the message body is read from standard input. Alternatively, the <b>-b</b> option allows the message body to be provided as part of the command.</p> <h2>OPTIONS</h2>
<p><b>-e</b>, <b>--exchange</b>=<i>exchange name</i></p>
<p>The name of the exchange to publish to. If omitted, the default exchange (also known as the nameless exchange) is used.</p>
<p><b>-r</b>, <b>--routing-key</b>=<i>routing key</i></p>
<p>The routing key to publish with. If omitted, an empty routing key is assumed. A routing key must be specified when publishing to the default exchange; in that case, according to the AMQP specification, the routing key corresponds to a queue name.</p>
<p><b>-p</b>, <b>--persistent</b></p>
<p>Use the persistent delivery mode. Without this option, non-persistent delivery is used.</p>
<p><b>-C</b>, <b>--content-type</b>=<i>MIME type</i></p>
<p>Specifies the content-type property for the message. If omitted, the content-type property is not set on the message.</p>
<p><b>-E</b>, <b>--content-encoding</b>=<i>content coding</i></p>
<p>Specifies the content-encoding property for the message. If omitted, the content-encoding property is not set on the message.</p>
<p><b>-b</b>, <b>--body</b>=<i>message body</i></p>
<p>Specifies the message body. If omitted, the message body is read from standard input.</p>
<p><b>-H</b>, <b>--header</b>=<i>header</i></p>
<p>Specifies an optional header in the form &quot;key: value&quot;.</p> <h2>EXAMPLES</h2>
<p>Send a short message, consisting of the word “Hello” to the queue “myqueue” via the default exchange:</p>  <pre>$ <b>amqp-publish -r myqueue -b Hello</b></pre> <p>Send some XML data from a file to the exchange “events”, with persistent delivery mode, setting the content-type property on the message to make the data format explicit:</p>  <pre>$ <b>amqp-publish -e events -p -C text/xml &lt;event.xml</b></pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-librabbitmq-tools/">librabbitmq-tools</a></b>(7) describes connection-related options common to all the RabbitMQ C Client tools.</p> <h2>AUTHOR</h2>
<p><b>The RabbitMQ Team &lt;</b><b></b><b>&lt;info@rabbitmq.com&gt;</b><b>&gt;</b></p>
