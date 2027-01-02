---
title: "Plack::Middleware::FixMissingBodyInRedirect(3)"
name: "plack-middleware-fixmissingbodyinredirect"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-middleware-fixmissingbodyinredirect/"
description: "Plack::Middleware::FixMissingBodyInRedirect – Plack::Middleware which sets body for redirect response, if it's not already set"
---

<p>Plack::Middleware::FixMissingBodyInRedirect – Plack::Middleware which sets body for redirect response, if it's not already set</p> <h2>VERSION</h2>
<p>version 0.12</p> <h2>SYNOPSIS</h2>
<pre><code>   use strict;
   use warnings;
   use Plack::Builder;
   my $app = sub { ...  };
   builder {
       enable "FixMissingBodyInRedirect";
       $app;
   };</code></pre><h2>DESCRIPTION</h2>
<p>This module sets body in redirect response, if it's not already set.</p> <h2>CONTRIBUTORS</h2>
<p>John Napiorkowski &lt;jjn1056@yahoo.com&gt;</p>
<p>Graham Knop &lt;haarg@haarg.org&gt;</p>
<p>n0body, Mark Ellis &lt;m@rkellis.com&gt;</p>
<p>ether, Karen Etheridge &lt;ether@cpan.org&gt;</p> <h2>AUTHOR</h2>
<p>Upasana &lt;me@upasana.me&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Upasana.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
