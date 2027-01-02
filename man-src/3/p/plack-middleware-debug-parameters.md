---
title: "Plack::Middleware::Debug::Parameters(3)"
name: "plack-middleware-debug-parameters"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-middleware-debug-parameters/"
description: "Plack::Middleware::Debug::Parameters – Parameters Panel"
---

<p>Plack::Middleware::Debug::Parameters – Parameters Panel</p> <h2>SYNOPSIS</h2>
<pre><code>    builder {
        enable 'Debug'; # load defaults
        enable 'Debug::Parameters', elements =&gt; [qw/headers cookies/];
        $app;
    };</code></pre><h2>DESCRIPTION</h2>
<p>return info about:</p>
<dl> 
<dt>request headers</dt> 
 
<dt>query parameters</dt> 
 
<dt>body parameters</dt> 
 
<dt>cookies</dt> 
 
<dt>session</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Plack::Middleware::Debug</p>
