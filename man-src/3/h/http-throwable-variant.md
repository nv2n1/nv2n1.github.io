---
title: "HTTP::Throwable::Variant(3)"
name: "http-throwable-variant"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-throwable-variant/"
description: "HTTP::Throwable::Variant – a package that constructs Moo-based HTTP::Throwables for you"
---

<p>HTTP::Throwable::Variant – a package that constructs Moo-based HTTP::Throwables for you</p> <h2>VERSION</h2>
<p>version 0.028</p> <h2>OVERVIEW</h2>
<p>This package is used by HTTP::Throwable::Factory to build exceptions at runtime. The exceptions are Moo-based, with MooX::StrictConstructor applied as well. It takes two arguments: &quot;superclasses&quot;, an arrayref of classes to extend, and &quot;roles&quot;, an arrayref of roles to compose.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan.little@iinteractive.com&gt;</li> <li>Ricardo Signes &lt;cpan@semiotic.systems&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
