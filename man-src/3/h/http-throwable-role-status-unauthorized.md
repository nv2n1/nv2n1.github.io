---
title: "HTTP::Throwable::Role::Status::Unauthorized(3)"
name: "http-throwable-role-status-unauthorized"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-throwable-role-status-unauthorized/"
description: "HTTP::Throwable::Role::Status::Unauthorized – 401 Unauthorized"
---

<p>HTTP::Throwable::Role::Status::Unauthorized – 401 Unauthorized</p> <h2>VERSION</h2>
<p>version 0.028</p> <h2>DESCRIPTION</h2>
<p>The request requires user authentication. The response MUST include a WWW-Authenticate header field containing a challenge applicable to the requested resource. The client MAY repeat the request with a suitable Authorization header field. If the request already included Authorization credentials, then the 401 response indicates that authorization has been refused for those credentials. If the 401 response contains the same challenge as the prior response, and the user agent has already attempted authentication at least once, then the user SHOULD be presented the entity that was given in the response, since that entity might include relevant diagnostic information.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>www_authenticate</h3>
<p>This is a required string or array of string that will be used to populate the 'WWW-Authenticate' header(s) when creating a PSGI response.</p> <h2>SEE ALSO</h2>
<p>HTTP Authentication: Basic and Digest Access Authentication - &lt;http://www.apps.ietf.org/rfc/rfc2617.html&gt;</p>
<p>WWW-Authenticate Header - &lt;http://www.apps.ietf.org/rfc/rfc2617.html#sec-3.2.1&gt;</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan.little@iinteractive.com&gt;</li> <li>Ricardo Signes &lt;cpan@semiotic.systems&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
