---
title: "Mojo::Cookie::Response(3)"
name: "mojo-cookie-response"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-cookie-response/"
description: "Mojo::Cookie::Response – HTTP response cookie"
---

<p>Mojo::Cookie::Response – HTTP response cookie</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::Cookie::Response;
  my $cookie = Mojo::Cookie::Response-&gt;new;
  $cookie-&gt;name('foo');
  $cookie-&gt;value('bar');
  say "$cookie";</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::Cookie::Response is a container for HTTP response cookies, based on RFC 6265 &lt;https://tools.ietf.org/html/rfc6265&gt;.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::Cookie::Response inherits all attributes from Mojo::Cookie and implements the following new ones.</p> <h3>domain</h3>
<pre>  my $domain = $cookie-&gt;domain;
  $cookie    = $cookie-&gt;domain('localhost');
</pre>
<p>Cookie domain.</p> <h3>expires</h3>
<pre>  my $expires = $cookie-&gt;expires;
  $cookie     = $cookie-&gt;expires(time + 60);
</pre>
<p>Expiration for cookie.</p> <h3>host_only</h3>
<pre>  my $bool = $cookie-&gt;host_only;
  $cookie  = $cookie-&gt;host_only($bool);
</pre>
<p>Host-only flag, indicating that the canonicalized request-host is identical to the cookie's &quot;domain&quot;.</p> <h3>httponly</h3>
<pre>  my $bool = $cookie-&gt;httponly;
  $cookie  = $cookie-&gt;httponly($bool);
</pre>
<p>HttpOnly flag, which can prevent client-side scripts from accessing this cookie.</p> <h3>max_age</h3>
<pre>  my $max_age = $cookie-&gt;max_age;
  $cookie     = $cookie-&gt;max_age(60);
</pre>
<p>Max age for cookie.</p> <h3>path</h3>
<pre>  my $path = $cookie-&gt;path;
  $cookie  = $cookie-&gt;path('/test');
</pre>
<p>Cookie path.</p> <h3>samesite</h3>
<pre>  my $samesite = $cookie-&gt;samesite;
  $cookie      = $cookie-&gt;samesite('Lax');
</pre>
<p>SameSite value.</p> <h3>secure</h3>
<pre>  my $bool = $cookie-&gt;secure;
  $cookie  = $cookie-&gt;secure($bool);
</pre>
<p>Secure flag, which instructs browsers to only send this cookie over HTTPS connections.</p> <h2>METHODS</h2>
<p>Mojo::Cookie::Response inherits all methods from Mojo::Cookie and implements the following new ones.</p> <h3>parse</h3>
<pre>  my $cookies = Mojo::Cookie::Response-&gt;parse('f=b; path=/');
</pre>
<p>Parse cookies.</p> <h3>to_string</h3>
<pre>  my $str = $cookie-&gt;to_string;
</pre>
<p>Render cookie.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
