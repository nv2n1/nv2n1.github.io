---
title: "WWW::Curl::Simple::Request(3)"
name: "www-curl-simple-request"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-curl-simple-request/"
description: "WWW::Curl::Simple::Request – A small class representing request/response"
---

<p>WWW::Curl::Simple::Request – A small class representing request/response</p> <h2>VERSION</h2>
<p>version 0.100191</p> <h2>DESCRIPTION</h2>
<p>Just a way to collect things used by both single and multi, and some WWW::Curl setup. You shouldn't need to use this class anywhere, although &quot;$curl-&gt;perform&quot; returns objects of this class.</p> <h2>ATTRIBUTES</h2> <h3>agent</h3>
<p>A String that will be sent as the user-agent string. Defaults to &quot;WWW::Curl::Simple/&quot; plus the current version number.</p> <h3>body</h3>
<p>The body of the response.</p> <h3>head</h3>
<p>The head of the response.</p> <h3>request</h3>
<p>The HTTP::Request object used to create this response.</p> <h3>simple_ua</h3>
<p>The WWW::Curl::Simple instance that generated this request.</p> <h3>easy</h3>
<p>The WWW::Curl::Easy object which created this response.</p> <h2>METHODS</h2> <h3>perform</h3>
<p>Performs the actual request through WWW::Curl::Easy. Used mostly in single request land. Will croak on errors.</p> <h3>response</h3>
<p>Returns a HTTP::Response that represents the response of this object.</p>
<p>Also sets request on the response object to the original request object.</p> <h2>AUTHOR</h2>
<p>Andreas Marienborg &lt;andremar@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Andreas Marienborg.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
