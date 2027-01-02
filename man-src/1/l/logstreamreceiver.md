---
title: "logstreamreceiver(1)"
name: "logstreamreceiver"
section: "1"
letter: "l"
url: "/docs/linux/man/1-logstreamreceiver/"
description: "logstreamreceiver – logstreamreceiver"
---

<p>logstreamreceiver – logstreamreceiver</p> <h2>SYNOPSIS</h2>
<pre><code>logstreamreceiver</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display usage and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Print version information and exit. [optional]</dd> 
<dt><b>--bind</b></dt> 
<dd>Address or socket to bind to [optional, default = &quot;localhost:50070&quot;]</dd>
</dl>
<p>Listens for LogStream API ByteStream.Write() requests and prints the received data to stdout.</p>
