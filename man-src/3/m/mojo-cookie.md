---
title: "Mojo::Cookie(3)"
name: "mojo-cookie"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-cookie/"
description: "Mojo::Cookie – HTTP cookie base class"
---

<p>Mojo::Cookie – HTTP cookie base class</p> <h2>SYNOPSIS</h2>
<pre><code>  package Mojo::Cookie::MyCookie;
  use Mojo::Base 'Mojo::Cookie';
  sub parse     {...}
  sub to_string {...}</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::Cookie is an abstract base class for HTTP cookie containers, based on RFC 6265 &lt;https://tools.ietf.org/html/rfc6265&gt;, like Mojo::Cookie::Request and Mojo::Cookie::Response.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::Cookie implements the following attributes.</p> <h3>name</h3>
<pre>  my $name = $cookie-&gt;name;
  $cookie  = $cookie-&gt;name('foo');
</pre>
<p>Cookie name.</p> <h3>value</h3>
<pre>  my $value = $cookie-&gt;value;
  $cookie   = $cookie-&gt;value('/test');
</pre>
<p>Cookie value.</p> <h2>METHODS</h2>
<p>Mojo::Cookie inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>parse</h3>
<pre>  my $cookies = $cookie-&gt;parse($str);
</pre>
<p>Parse cookies. Meant to be overloaded in a subclass.</p> <h3>to_string</h3>
<pre>  my $str = $cookie-&gt;to_string;
</pre>
<p>Render cookie. Meant to be overloaded in a subclass.</p> <h2>OPERATORS</h2>
<p>Mojo::Cookie overloads the following operators.</p> <h3>bool</h3>
<pre>  my $bool = !!$cookie;
</pre>
<p>Always true.</p> <h3>stringify</h3>
<pre>  my $str = &quot;$cookie&quot;;
</pre>
<p>Alias for &quot;to_string&quot;.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
