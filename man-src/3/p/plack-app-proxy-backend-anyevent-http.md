---
title: "Plack::App::Proxy::Backend::AnyEvent::HTTP(3)"
name: "plack-app-proxy-backend-anyevent-http"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-app-proxy-backend-anyevent-http/"
description: "Plack::App::Proxy::Backend::AnyEvent::HTTP – backend which uses AnyEvent::HTTP"
---

<p>Plack::App::Proxy::Backend::AnyEvent::HTTP – backend which uses AnyEvent::HTTP</p> <h2>SYNOPSIS</h2>
<pre><code>  my $app = Plack::App::Proxy-&gt;new(backend =&gt; 'AnyEvent::HTTP')-&gt;to_app;</code></pre><h2>DESCRIPTION</h2>
<p>This backend uses AnyEvent::HTTP to make HTTP requests. This is the default backend used when no backend is specified in the constructor.</p> <h2>AUTHOR</h2>
<p>Lee Aylward</p>
<p>Masahiro Honma</p>
<p>Tatsuhiko Miyagawa</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
