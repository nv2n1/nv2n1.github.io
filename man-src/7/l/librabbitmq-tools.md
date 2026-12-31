---
title: "librabbitmq-tools(7)"
name: "librabbitmq-tools"
section: "7"
letter: "l"
url: "/docs/linux/man/7-librabbitmq-tools/"
description: "librabbitmq-tools – Command line AMQP tools"
---

<p>librabbitmq-tools – Command line AMQP tools</p> <h2>DESCRIPTION</h2>
<p>A set of command line AMQP tools based on librabbitmq. This page describes common options and conventions used by all of the tools.</p> <h2>COMMON OPTIONS</h2>
<p><b>-u</b>, <b>--url</b>=<i>amqp://...</i></p>
<p>The AMQP URL to connect to. Takes precedence over the <b>AMQP_URL</b> environment variable. If neither is given, the default connection parameters are used.</p>
<p><b>-s</b>, <b>--server</b>=<i>hostname:port</i></p>
<p>The host name (or address) to connect to. Defaults to localhost. The port number may also be specified; if omitted, it defaults to the standard AMQP port number (5672).</p>
<p><b>--vhost</b>=<i>vhost</i></p>
<p>The AMQP vhost to specify when connecting. Defaults to /.</p>
<p><b>--username</b>=<i>username</i></p>
<p>The username to authenticate to the AMQP server with. Defaults to guest.</p>
<p><b>--password</b>=<i>password</i></p>
<p>The password to authenticate to the AMQP server with. Defaults to guest.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p><b>AMQP_URL</b></p>
<p>Specifies the default AMQP URL to connect to. Ignored if any connection option (<b>--url</b>, <b>--server</b>, <b>--port</b>, <b>--username</b>, <b>--password</b>, or <b>--vhost</b>) is given on the command line.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-amqp-publish/">amqp-publish</a></b>(1), <b><a href="/docs/linux/man/1-amqp-consume/">amqp-consume</a></b>(1), <b><a href="/docs/linux/man/1-amqp-get/">amqp-get</a></b>(1)</p> <h2>AUTHOR</h2>
<p><b>The RabbitMQ Team &lt;</b><b></b><b>&lt;info@rabbitmq.com&gt;</b><b>&gt;</b></p>
