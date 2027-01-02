---
title: "HTTP::Throwable::Role::BoringText(3)"
name: "http-throwable-role-boringtext"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-throwable-role-boringtext/"
description: "HTTP::Throwable::Role::BoringText – provide the simplest text_body method possible"
---

<p>HTTP::Throwable::Role::BoringText – provide the simplest text_body method possible</p> <h2>VERSION</h2>
<p>version 0.028</p> <h2>OVERVIEW</h2>
<p>This role is as simple as can be. It provides a single method, &quot;text_body&quot;, which returns the result of calling the &quot;status_line&quot; method.</p>
<p>This method exists so that exception classes can easily be compatible with the HTTP::Throwable::Role::TextBody role to provide a plain text body when converted to an HTTP message. Most of the core well-known exception types consume this method.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan.little@iinteractive.com&gt;</li> <li>Ricardo Signes &lt;cpan@semiotic.systems&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
