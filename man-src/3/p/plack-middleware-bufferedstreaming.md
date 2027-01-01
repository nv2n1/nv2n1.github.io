---
title: "Plack::Middleware::BufferedStreaming(3)"
name: "plack-middleware-bufferedstreaming"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-middleware-bufferedstreaming/"
description: "Plack::Middleware::BufferedStreaming – Enable buffering for non-streaming aware servers"
---

<p>Plack::Middleware::BufferedStreaming – Enable buffering for non-streaming aware servers</p> <h2>SYNOPSIS</h2>
<pre><code>  enable "BufferedStreaming";</code></pre><h2>DESCRIPTION</h2>
<p>Plack::Middleware::BufferedStreaming is a PSGI middleware component that wraps the application that uses &quot;psgi.streaming&quot; interface to run on the servers that do not support the interface, by buffering the writer output to a temporary buffer.</p>
<p>This middleware doesn't do anything and bypass the application if the server supports &quot;psgi.streaming&quot; interface, unless you set &quot;force&quot; option (see below).</p> <h2>OPTIONS</h2>
<dl> 
<dt>force</dt> 
<dd>Force enable this middleware only if the container supports &quot;psgi.streaming&quot;.</dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman</p>
<p>Tatsuhiko Miyagawa</p>
