---
title: "HTTP::Throwable::Role::Redirect(3)"
name: "http-throwable-role-redirect"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-throwable-role-redirect/"
description: "HTTP::Throwable::Role::Redirect – an exception that is a redirect"
---

<p>HTTP::Throwable::Role::Redirect – an exception that is a redirect</p> <h2>VERSION</h2>
<p>version 0.028</p> <h2>OVERVIEW</h2>
<p>This is an extremely simple method used by most of the 3xx series of exceptions. It adds a &quot;location&quot; attribute that will be provided as the Location header when the exception is converted to an HTTP message.</p>
<p>Note that &quot;MultipleChoices,&quot; the 300 status code is <i>not</i> currently a redirect, as its Location header is optional. This may change in the future of the semantics of this role are refined.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan.little@iinteractive.com&gt;</li> <li>Ricardo Signes &lt;cpan@semiotic.systems&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
