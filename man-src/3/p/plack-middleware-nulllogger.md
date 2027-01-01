---
title: "Plack::Middleware::NullLogger(3)"
name: "plack-middleware-nulllogger"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-middleware-nulllogger/"
description: "Plack::Middleware::NullLogger – Send logs to /dev/null"
---

<p>Plack::Middleware::NullLogger – Send logs to /dev/null</p> <h2>SYNOPSIS</h2>
<pre><code>  enable "NullLogger";</code></pre><h2>DESCRIPTION</h2>
<p>NullLogger is a middleware component that receives logs and does nothing but discarding them. Might be useful to shut up all the logs from frameworks in one shot.</p> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa</p>
