---
title: "celery-inspect(1)"
name: "celery-inspect"
section: "1"
letter: "c"
url: "/docs/linux/man/1-celery-inspect/"
description: "celery-inspect – Inspect the workers by sending them the..."
---

<p>celery-inspect – Inspect the workers by sending them the...</p> <h2>SYNOPSIS</h2>
<pre><code>celery inspect [OPTIONS] COMMAND</code></pre><h2>DESCRIPTION</h2>
<p>Inspect the workers by sending them the COMMAND inspect command.</p>
<p>Availability: RabbitMQ (AMQP) and Redis transports.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--list</b></dt> 
<dd>List available inspect commands and exit.</dd> 
<dt><b>-t,</b> --timeout FLOAT</dt> 
<dd>Timeout in seconds waiting for reply.</dd> 
<dt><b>-d,</b> --destination COMMA SEPARATED LIST</dt> 
<dd>Comma separated list of destination node names.</dd> 
<dt><b>-j,</b> --json</dt> 
<dd>Use json as output format.</dd>
</dl>
