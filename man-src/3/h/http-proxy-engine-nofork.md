---
title: "HTTP::Proxy::Engine::NoFork(3)"
name: "http-proxy-engine-nofork"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-proxy-engine-nofork/"
description: "HTTP::Proxy::Engine::NoFork – A basic, non forking HTTP::Proxy engine"
---

<p>HTTP::Proxy::Engine::NoFork – A basic, non forking HTTP::Proxy engine</p> <h2>SYNOPSIS</h2>
<pre><code>    use HTTP::Proxy;
    my $proxy = HTTP::Proxy-&gt;new( engine =&gt; 'NoFork' );</code></pre><h2>DESCRIPTION</h2>
<p>The HTTP::Proxy::Engine::NoFork engine runs the proxy without forking.</p> <h2>METHODS</h2>
<dl> 
<dt><b>start()</b></dt> 
<dd>Initialise the engine.</dd> 
<dt><b>run()</b></dt> 
<dd>Implements the non-forking logic by calling &quot;$proxy-&gt;serve_requests()&quot; directly.</dd>
</dl> <h2>SEE ALSO</h2>
<p>HTTP::Proxy, HTTP::Proxy::Engine.</p> <h2>AUTHOR</h2>
<p>Philippe &quot;BooK&quot; Bruhat, &quot;&lt;book@cpan.org&gt;&quot;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005-2015, Philippe Bruhat.</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it or modify it under the same terms as Perl itself.</p>
