---
title: "HTTP::Throwable::Role::Status::MethodNotAllowed(3)"
name: "http-throwable-role-status-methodnotallowed"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-throwable-role-status-methodnotallowed/"
description: "HTTP::Throwable::Role::Status::MethodNotAllowed – 405 Method Not Allowed"
---

<p>HTTP::Throwable::Role::Status::MethodNotAllowed – 405 Method Not Allowed</p> <h2>VERSION</h2>
<p>version 0.028</p> <h2>DESCRIPTION</h2>
<p>The method specified in the Request-Line is not allowed for the resource identified by the Request-URI. The response MUST include an Allow header containing a list of valid methods for the requested resource.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>allow</h3>
<p>This is an ArrayRef of HTTP methods, it is required and the HTTP methods will be type checked to ensure validity and uniqueness.</p> <h2>SEE ALSO</h2>
<p>HTTP Methods - &lt;http://www.w3.org/Protocols/rfc2616/rfc2616-sec9.html&gt;</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan.little@iinteractive.com&gt;</li> <li>Ricardo Signes &lt;cpan@semiotic.systems&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
