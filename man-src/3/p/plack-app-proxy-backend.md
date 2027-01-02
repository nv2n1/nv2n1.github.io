---
title: "Plack::App::Proxy::Backend(3)"
name: "plack-app-proxy-backend"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-app-proxy-backend/"
description: "Plack::App::Proxy::Backend – pluggable backend for making the actual HTTP request"
---

<p>Plack::App::Proxy::Backend – pluggable backend for making the actual HTTP request</p> <h2>SYNOPSIS</h2>
<pre><code>  package Plack::App::Proxy::Backend::foo;
  use parent 'Plack::App::Proxy::Backend';
  sub call {
      my $self = shift;
      my ($env) = @_;
      # ...
  }</code></pre><h2>DESCRIPTION</h2>
<p>This is a base class for HTTP backends for Plack::App::Proxy.</p> <h2>AUTHOR</h2>
<p>Lee Aylward</p>
<p>Masahiro Honma</p>
<p>Tatsuhiko Miyagawa</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
