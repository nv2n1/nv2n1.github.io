---
title: "Catalyst::ActionRole::NoSSL(3)"
name: "catalyst-actionrole-nossl"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-actionrole-nossl/"
description: "Catalyst::ActionRole::NoSSL – Force an action to be plain."
---

<p>Catalyst::ActionRole::NoSSL – Force an action to be plain.</p> <h2>VERSION</h2>
<p>version 1.00</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyApp::Controller::Foo;
  use parent qw/Catalyst::Controller::ActionRole/;
  sub bar : Local Does('RequireSSL') { ... }
  sub bar : Local Does('NoSSL') { ... }</code></pre><h2>AUTHOR</h2>
<p>Simon Elliott &lt;cpan@papercreatures.com&gt;</p> <h2>THANKS</h2>
<p>Andy Grundman, &lt;andy@hybridized.org&gt; for the original RequireSSL Plugin</p>
<p>t0m (Tomas Doran), zamolxes (Bogdan Lucaciu)</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009 by Simon Elliott</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
