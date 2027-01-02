---
title: "HTTP::Throwable::Role::Status::NotAcceptable(3)"
name: "http-throwable-role-status-notacceptable"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-throwable-role-status-notacceptable/"
description: "HTTP::Throwable::Role::Status::NotAcceptable – 406 Not Acceptable"
---

<p>HTTP::Throwable::Role::Status::NotAcceptable – 406 Not Acceptable</p> <h2>VERSION</h2>
<p>version 0.028</p> <h2>DESCRIPTION</h2>
<p>The resource identified by the request is only capable of generating response entities which have content characteristics not acceptable according to the accept headers sent in the request.</p>
<p>Unless it was a HEAD request, the response SHOULD include an entity containing a list of available entity characteristics and location(s) from which the user or user agent can choose the one most appropriate. The entity format is specified by the media type given in the Content-Type header field. Depending upon the format and the capabilities of the user agent, selection of the most appropriate choice MAY be performed automatically. However, this specification does not define any standard for such automatic selection.</p>

<pre>  Note: HTTP/1.1 servers are allowed to return responses which are
  not acceptable according to the accept headers sent in the
  request. In some cases, this may even be preferable to sending a
  406 response. User agents are encouraged to inspect the headers of
  an incoming response to determine if it is acceptable.
</pre>
<p>If the response could be unacceptable, a user agent SHOULD temporarily stop receipt of more data and query the user for a decision on further actions.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan.little@iinteractive.com&gt;</li> <li>Ricardo Signes &lt;cpan@semiotic.systems&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
