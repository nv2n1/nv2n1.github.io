---
title: "HTTP::CookieJar::LWP(3)"
name: "http-cookiejar-lwp"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-cookiejar-lwp/"
description: "HTTP::CookieJar::LWP – LWP adapter for HTTP::CookieJar"
---

<p>HTTP::CookieJar::LWP – LWP adapter for HTTP::CookieJar</p> <h2>VERSION</h2>
<p>version 0.014</p> <h2>SYNOPSIS</h2>
<pre><code>  use LWP::UserAgent;
  use HTTP::CookieJar::LWP;
  my $ua = LWP::UserAgent-&gt;new(
    cookie_jar =&gt; HTTP::CookieJar::LWP-&gt;new
  );</code></pre><h2>DESCRIPTION</h2>
<p>This module is an experimental adapter to make HTTP::CookieJar work with LWP. It implements the two methods that &quot;LWP&quot; calls from HTTP::Cookies.</p>
<p>It is not a general-purpose drop-in replacement for &quot;HTTP::Cookies&quot; in any other way.</p> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
