---
title: "HTTP::Throwable::Role::Status::RequestEntityTooLarge(3)"
name: "http-throwable-role-status-requestentitytoolarge"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-throwable-role-status-requestentitytoolarge/"
description: "HTTP::Throwable::Role::Status::RequestEntityTooLarge – 413 Request Entity Too Large"
---

<p>HTTP::Throwable::Role::Status::RequestEntityTooLarge – 413 Request Entity Too Large</p> <h2>VERSION</h2>
<p>version 0.028</p> <h2>DESCRIPTION</h2>
<p>The server is refusing to process a request because the request entity is larger than the server is willing or able to process. The server MAY close the connection to prevent the client from continuing the request.</p>
<p>If the condition is temporary, the server SHOULD include a Retry-After header field to indicate that it is temporary and after what time the client MAY try again.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>retry_after</h3>
<p>This is an optional string to be used to add a Retry-After header in the PSGI response.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan.little@iinteractive.com&gt;</li> <li>Ricardo Signes &lt;cpan@semiotic.systems&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
