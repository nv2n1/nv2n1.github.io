---
title: "HTTP::Throwable::Role::Status::PermanentRedirect(3)"
name: "http-throwable-role-status-permanentredirect"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-throwable-role-status-permanentredirect/"
description: "HTTP::Throwable::Role::Status::PermanentRedirect – 308 Permanent Redirect"
---

<p>HTTP::Throwable::Role::Status::PermanentRedirect – 308 Permanent Redirect</p> <h2>VERSION</h2>
<p>version 0.028</p> <h2>DESCRIPTION</h2>
<p>This status code is defined in RFC 7238 &lt;http://tools.ietf.org/html/rfc7238&gt;.</p>
<p>The 308 (Permanent Redirect) status code indicates that the target resource has been assigned a new permanent URI and any future references to this resource ought to use one of the enclosed URIs.</p>
<p>The server SHOULD generate a Location header field ([RFC7231], Section 7.1.2) in the response containing a preferred URI reference for the new permanent URI. The user agent MAY use the Location field value for automatic redirection. The server's response payload usually contains a short hypertext note with a hyperlink to the new URI(s).</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan.little@iinteractive.com&gt;</li> <li>Ricardo Signes &lt;cpan@semiotic.systems&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
