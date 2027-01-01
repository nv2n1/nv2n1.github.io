---
title: "Mojo::Cookie::Request(3)"
name: "mojo-cookie-request"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-cookie-request/"
description: "Mojo::Cookie::Request – HTTP request cookie"
---

<p>Mojo::Cookie::Request – HTTP request cookie</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::Cookie::Request;
  my $cookie = Mojo::Cookie::Request-&gt;new;
  $cookie-&gt;name('foo');
  $cookie-&gt;value('bar');
  say "$cookie";</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::Cookie::Request is a container for HTTP request cookies, based on RFC 6265 &lt;https://tools.ietf.org/html/rfc6265&gt;.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::Cookie::Request inherits all attributes from Mojo::Cookie.</p> <h2>METHODS</h2>
<p>Mojo::Cookie::Request inherits all methods from Mojo::Cookie and implements the following new ones.</p> <h3>parse</h3>
<pre>  my $cookies = Mojo::Cookie::Request-&gt;parse('f=b; g=a');
</pre>
<p>Parse cookies.</p> <h3>to_string</h3>
<pre>  my $str = $cookie-&gt;to_string;
</pre>
<p>Render cookie.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
