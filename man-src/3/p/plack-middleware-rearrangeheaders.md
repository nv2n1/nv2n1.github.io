---
title: "Plack::Middleware::RearrangeHeaders(3)"
name: "plack-middleware-rearrangeheaders"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-middleware-rearrangeheaders/"
description: "Plack::Middleware::RearrangeHeaders – Reorder HTTP headers for buggy clients"
---

<p>Plack::Middleware::RearrangeHeaders – Reorder HTTP headers for buggy clients</p> <h2>SYNOPSIS</h2>
<pre><code>  use Plack::Builder;
  my $app = sub {
      return [ 200, [
          'Last-Modified' =&gt; 'Wed, 23 Sep 2009 13:36:33 GMT',
          'Content-Type' =&gt; 'text/plain',
          'ETag' =&gt; 'foo bar',
      ], [ 'Hello Foo' ] ];
  };
  builder {
      enable "Plack::Middleware::RearrangeHeaders";
      $app;
  };</code></pre><h2>DESCRIPTION</h2>
<p>Plack::Middleware::RearrangeHeaders sorts HTTP headers based on &quot;Good Practice&quot; i.e.:</p>

<pre>  # &quot;Good Practice&quot; order of HTTP message headers:
  #    - Response-Headers
  #    - Entity-Headers
</pre>
<p>to work around buggy clients like very old MSIE or broken HTTP proxy servers. Most clients today don't (and shouldn't) care about HTTP header order but if you're too pedantic or have some environments where you need to deal with buggy clients like above, this might be useful.</p> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa</p> <h2>SEE ALSO</h2>
<p>HTTP::Headers</p>
