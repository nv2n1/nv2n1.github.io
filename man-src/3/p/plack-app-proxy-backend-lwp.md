---
title: "Plack::App::Proxy::Backend::LWP(3)"
name: "plack-app-proxy-backend-lwp"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-app-proxy-backend-lwp/"
description: "Plack::App::Proxy::Backend::LWP – backend which uses LWP::UserAgent"
---

<p>Plack::App::Proxy::Backend::LWP – backend which uses LWP::UserAgent</p> <h2>SYNOPSIS</h2>
<pre><code>  my $app = Plack::App::Proxy-&gt;new(backend =&gt; 'LWP')-&gt;to_app;</code></pre><h2>DESCRIPTION</h2>
<p>This backend uses LWP::UserAgent to make HTTP requests.</p> <h2>AUTHOR</h2>
<p>Lee Aylward</p>
<p>Masahiro Honma</p>
<p>Tatsuhiko Miyagawa</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
