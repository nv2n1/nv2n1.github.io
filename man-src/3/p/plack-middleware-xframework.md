---
title: "Plack::Middleware::XFramework(3)"
name: "plack-middleware-xframework"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-middleware-xframework/"
description: "Plack::Middleware::XFramework – Sample middleware to add X-Framework"
---

<p>Plack::Middleware::XFramework – Sample middleware to add X-Framework</p> <h2>SYNOPSIS</h2>
<pre><code>  enable "Plack::Middleware::XFramework", framework =&gt; "Catalyst";</code></pre><h2>DESCRIPTION</h2>
<p>This middleware adds &quot;X-Framework&quot; header to the HTTP response.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>framework</dt> 
<dd>Sets the string value of &quot;X-Framework&quot; header. If not set, the header is not set to the response.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Plack::Middleware</p>
