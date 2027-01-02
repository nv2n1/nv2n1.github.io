---
title: "HTTP::Throwable::Role::TextBody(3)"
name: "http-throwable-role-textbody"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-throwable-role-textbody/"
description: "HTTP::Throwable::Role::TextBody – an exception with a plaintext body"
---

<p>HTTP::Throwable::Role::TextBody – an exception with a plaintext body</p> <h2>VERSION</h2>
<p>version 0.028</p> <h2>OVERVIEW</h2>
<p>This is a very simple role, implementing the required &quot;as_string&quot;, &quot;body&quot;, and &quot;body_headers&quot; for HTTP::Throwable. In turn, it requires that a &quot;text_body&quot; method be provided.</p>
<p>When an HTTP::Throwable exception uses this role, its PSGI response will have a &quot;text/plain&quot; content type and will send the result of calling its &quot;text_body&quot; method as the response body. It will also stringify to the text body.</p>
<p>The role HTTP::Throwable::Role::BoringText can be useful to provide a &quot;text_body&quot; method that issues the &quot;status_line&quot; as the body.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan.little@iinteractive.com&gt;</li> <li>Ricardo Signes &lt;cpan@semiotic.systems&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
