---
title: "HTTP::Throwable::Role::Status::MovedPermanently(3)"
name: "http-throwable-role-status-movedpermanently"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-throwable-role-status-movedpermanently/"
description: "HTTP::Throwable::Role::Status::MovedPermanently – 301 Moved Permanently"
---

<p>HTTP::Throwable::Role::Status::MovedPermanently – 301 Moved Permanently</p> <h2>VERSION</h2>
<p>version 0.028</p> <h2>DESCRIPTION</h2>
<p>The requested resource has been assigned a new permanent URI and any future references to this resource SHOULD use one of the returned URIs. Clients with link editing capabilities ought to automatically re-link references to the Request-URI to one or more of the new references returned by the server, where possible. This response is cacheable unless indicated otherwise.</p>
<p>The new permanent URI SHOULD be given by the Location field in the response. Unless the request method was HEAD, the entity of the response SHOULD contain a short hypertext note with a hyperlink to the new URI(s).</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan.little@iinteractive.com&gt;</li> <li>Ricardo Signes &lt;cpan@semiotic.systems&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
