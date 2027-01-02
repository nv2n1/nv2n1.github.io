---
title: "celery-control(1)"
name: "celery-control"
section: "1"
letter: "c"
url: "/docs/linux/man/1-celery-control/"
description: "celery-control – Send the COMMAND control command to the..."
---

<p>celery-control – Send the COMMAND control command to the...</p> <h2>SYNOPSIS</h2>
<pre><code>celery control [OPTIONS] COMMAND</code></pre><h2>DESCRIPTION</h2>
<p>Send the COMMAND control command to the workers.</p>
<p>Availability: RabbitMQ (AMQP), Redis, and MongoDB transports.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--list</b></dt> 
<dd>List available control commands and exit.</dd> 
<dt><b>-t,</b> --timeout FLOAT</dt> 
<dd>Timeout in seconds waiting for reply.</dd> 
<dt><b>-d,</b> --destination COMMA SEPARATED LIST</dt> 
<dd>Comma separated list of destination node names.</dd> 
<dt><b>-j,</b> --json</dt> 
<dd>Use json as output format.</dd>
</dl>
