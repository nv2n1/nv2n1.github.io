---
title: "Plack::Middleware::JSONP(3)"
name: "plack-middleware-jsonp"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-middleware-jsonp/"
description: "Plack::Middleware::JSONP – Wraps JSON response in JSONP if callback parameter is specified"
---

<p>Plack::Middleware::JSONP – Wraps JSON response in JSONP if callback parameter is specified</p> <h2>SYNOPSIS</h2>
<pre><code>    enable "JSONP", callback_key =&gt; 'jsonp';</code></pre><h2>DESCRIPTION</h2>
<p>Plack::Middleware::JSONP wraps JSON response, which has Content-Type value either &quot;text/javascript&quot; or &quot;application/json&quot; as a JSONP response which is specified with the &quot;callback&quot; query parameter. The name of the parameter can be set while enabling the middleware.</p>
<p>This middleware only works with a non-streaming response, and doesn't touch the response otherwise.</p> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa</p> <h2>SEE ALSO</h2>
<p>Plack</p>
