---
title: "Plack::Middleware::RemoveRedundantBody(3)"
name: "plack-middleware-removeredundantbody"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-middleware-removeredundantbody/"
description: "Plack::Middleware::RemoveRedundantBody – Plack::Middleware which removes body for HTTP response if it's not required"
---

<p>Plack::Middleware::RemoveRedundantBody – Plack::Middleware which removes body for HTTP response if it's not required</p> <h2>VERSION</h2>
<p>version 0.09</p> <h2>SYNOPSIS</h2>
<pre><code>   use strict;
   use warnings;
   use Plack::Builder;
   my $app = sub { ...  };
   builder {
       enable "RemoveRedundantBody";
       $app;
   };</code></pre><h2>DESCRIPTION</h2>
<p>This module removes body in HTTP response, if it's not required.</p> <h2>CONTRIBUTORS</h2>
<p>John Napiorkowski &lt;jjn1056@yahoo.com&gt;</p>
<p>Karen Etheridge &lt;ether@cpan.org&gt;</p>
<p>Aristotle Pagaltzis &lt;pagaltzis@gmx.de&gt;</p>
<p>Tomohiro Hosaka &lt;hello@bokut.in&gt;</p>
<p>Robert Rothenberg &lt;rrwo@cpan.org&gt;</p> <h2>AUTHOR</h2>
<p>Upasana &lt;me@upasana.me&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2019 by Upasana.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
