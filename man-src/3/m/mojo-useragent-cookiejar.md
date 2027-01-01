---
title: "Mojo::UserAgent::CookieJar(3)"
name: "mojo-useragent-cookiejar"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-useragent-cookiejar/"
description: "Mojo::UserAgent::CookieJar – Cookie jar for HTTP user agents"
---

<p>Mojo::UserAgent::CookieJar – Cookie jar for HTTP user agents</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::UserAgent::CookieJar;
  # Add response cookies
  my $jar = Mojo::UserAgent::CookieJar-&gt;new;
  $jar-&gt;add(
    Mojo::Cookie::Response-&gt;new(
      name   =&gt; 'foo',
      value  =&gt; 'bar',
      domain =&gt; 'localhost',
      path   =&gt; '/test'
    )
  );
  # Find request cookies
  for my $cookie (@{$jar-&gt;find(Mojo::URL-&gt;new('http://localhost/test'))}) {
    say $cookie-&gt;name;
    say $cookie-&gt;value;
  }</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::UserAgent::CookieJar is a minimalistic and relaxed cookie jar used by Mojo::UserAgent, based on RFC 6265 &lt;https://tools.ietf.org/html/rfc6265&gt;.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::UserAgent::CookieJar implements the following attributes.</p> <h3>file</h3>
<pre>  my $file = $jar-&gt;file;
  $jar     = $jar-&gt;file('/home/sri/cookies.txt');
</pre>
<p>File to &quot;load&quot; cookies from and &quot;save&quot; cookies to in Netscape format.</p>

<pre>  # Save cookies to file
  $jar-&gt;file('cookies.txt')-&gt;save;
  # Empty cookie jar and load cookies from file
  $jar-&gt;file('cookies.txt')-&gt;empty-&gt;load;
</pre> <h3>ignore</h3>
<pre>  my $ignore = $jar-&gt;ignore;
  $jar       = $jar-&gt;ignore(sub {...});
</pre>
<p>A callback used to decide if a cookie should be ignored by &quot;collect&quot;.</p>

<pre>  # Ignore all cookies
  $jar-&gt;ignore(sub { 1 });
  # Ignore cookies for domains &quot;com&quot;, &quot;net&quot; and &quot;org&quot;
  $jar-&gt;ignore(sub ($cookie) {
    return undef unless my $domain = $cookie-&gt;domain;
    return $domain eq 'com' || $domain eq 'net' || $domain eq 'org';
  });
</pre> <h3>max_cookie_size</h3>
<pre>  my $size = $jar-&gt;max_cookie_size;
  $jar     = $jar-&gt;max_cookie_size(4096);
</pre>
<p>Maximum cookie size in bytes, defaults to 4096 (4KiB).</p> <h2>METHODS</h2>
<p>Mojo::UserAgent::CookieJar inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>add</h3>
<pre>  $jar = $jar-&gt;add(@cookies);
</pre>
<p>Add multiple Mojo::Cookie::Response objects to the jar.</p> <h3>all</h3>
<pre>  my $cookies = $jar-&gt;all;
</pre>
<p>Return all Mojo::Cookie::Response objects that are currently stored in the jar.</p>

<pre>  # Names of all cookies
  say $_-&gt;name for @{$jar-&gt;all};
</pre> <h3>collect</h3>
<pre>  $jar-&gt;collect(Mojo::Transaction::HTTP-&gt;new);
</pre>
<p>Collect response cookies from transaction.</p> <h3>empty</h3>
<pre>  $jar = $jar-&gt;empty;
</pre>
<p>Empty the jar.</p> <h3>find</h3>
<pre>  my $cookies = $jar-&gt;find(Mojo::URL-&gt;new);
</pre>
<p>Find Mojo::Cookie::Request objects in the jar for Mojo::URL object.</p>

<pre>  # Names of all cookies found
  say $_-&gt;name for @{$jar-&gt;find(Mojo::URL-&gt;new('http://example.com/foo'))};
</pre> <h3>load</h3>
<pre>  $jar = $jar-&gt;load;
</pre>
<p>Load cookies from &quot;file&quot;.</p> <h3>prepare</h3>
<pre>  $jar-&gt;prepare(Mojo::Transaction::HTTP-&gt;new);
</pre>
<p>Prepare request cookies for transaction.</p> <h3>save</h3>
<pre>  $jar = $jar-&gt;save;
</pre>
<p>Save cookies to &quot;file&quot;.</p> <h3>to_string</h3>
<pre>  my $string = $jar-&gt;to_string;
</pre>
<p>Stringify cookies in Netscape format.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
