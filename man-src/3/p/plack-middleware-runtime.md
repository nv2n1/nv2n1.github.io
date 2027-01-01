---
title: "Plack::Middleware::Runtime(3)"
name: "plack-middleware-runtime"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-middleware-runtime/"
description: "Plack::Middleware::Runtime – Sets an X-Runtime response header"
---

<p>Plack::Middleware::Runtime – Sets an X-Runtime response header</p> <h2>SYNOPSIS</h2>
<pre><code>  enable "Runtime";</code></pre><h2>DESCRIPTION</h2>
<p>Plack::Middleware::Runtime is a Plack middleware component that sets the application's response time (in seconds) in the <i>X-Runtime</i> HTTP response header.</p> <h2>OPTIONS</h2>
<dl> 
<dt>header_name</dt> 
<dd>Name of the header. Defaults to <i>X-Runtime</i>.</dd>
</dl> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa</p> <h2>SEE ALSO</h2>
<p>Time::HiRes Rack::Runtime</p>
