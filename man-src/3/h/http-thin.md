---
title: "HTTP::Thin(3)"
name: "http-thin"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-thin/"
description: "HTTP::Thin – A Thin Wrapper around HTTP::Tiny to play nice with HTTP::Message"
---

<p>HTTP::Thin – A Thin Wrapper around HTTP::Tiny to play nice with HTTP::Message</p> <h2>VERSION</h2>
<p>version 0.006</p> <h2>SYNOPSIS</h2>
<pre><code>    use 5.12.1;
    use HTTP::Request::Common;
    use HTTP::Thin;
    say HTTP::Thin-&gt;new()-&gt;request(GET 'http://example.com')-&gt;as_string;</code></pre><h2>DESCRIPTION</h2>
<p>WARNING: This module is untested beyond the very basics. The implementation is simple enough that it shouldn't do evil things but, yeah it's still not approved for use by small children.</p>
<p>&quot;HTTP::Thin&quot; is a thin wrapper around HTTP::Tiny adding the ability to pass in HTTP::Request objects and get back HTTP::Response objects. The maintainers of HTTP::Tiny, justifiably, don't want to have to maintain compatibility but many other projects already consume the HTTP::Message objects. This is just glue code doing what it does best.</p> <h2>METHODS</h2> <h3>request</h3>
<p>In addition to the parameters documented in HTTP::Tiny, &quot;HTTP::Thin&quot; takes HTTP::Request objects as well.</p>
<p>The return value is an HTTP::Response object.</p> <h2>WHY?</h2>
<p>A conversation on IRC lead to &quot;mst&quot;, &quot;ether&quot;, and I agreeing that this would be a useful module but probably not worth the effort. I wrote it anyway to get it out of my head.</p> <h2>AUTHOR</h2>
<p>Chris Prather &lt;chris@prather.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Chris Prather.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Aran Deltac &lt;aran@ziprecruiter.com&gt;</li> <li>Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt;</li>
</ul>
