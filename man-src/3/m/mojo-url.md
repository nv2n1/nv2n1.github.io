---
title: "Mojo::URL(3)"
name: "mojo-url"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-url/"
description: "Mojo::URL – Uniform Resource Locator"
---

<p>Mojo::URL – Uniform Resource Locator</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::URL;
  # Parse
  my $url = Mojo::URL-&gt;new('http://sri:foo@example.com:3000/foo?foo=bar#23');
  say $url-&gt;scheme;
  say $url-&gt;userinfo;
  say $url-&gt;host;
  say $url-&gt;port;
  say $url-&gt;path;
  say $url-&gt;query;
  say $url-&gt;fragment;
  # Build
  my $url = Mojo::URL-&gt;new;
  $url-&gt;scheme('http');
  $url-&gt;host('example.com');
  $url-&gt;port(3000);
  $url-&gt;path('/foo/bar');
  $url-&gt;query(foo =&gt; 'bar');
  $url-&gt;fragment(23);
  say "$url";</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::URL implements a subset of RFC 3986 &lt;https://tools.ietf.org/html/rfc3986&gt;, RFC 3987 &lt;https://tools.ietf.org/html/rfc3987&gt; and the URL Living Standard &lt;https://url.spec.whatwg.org&gt; for Uniform Resource Locators with support for IDNA and IRIs.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::URL implements the following attributes.</p> <h3>base</h3>
<pre>  my $base = $url-&gt;base;
  $url     = $url-&gt;base(Mojo::URL-&gt;new);
</pre>
<p>Base of this URL, defaults to a Mojo::URL object.</p>

<pre>  &quot;http://example.com/a/b?c&quot;
  Mojo::URL-&gt;new(&quot;/a/b?c&quot;)-&gt;base(Mojo::URL-&gt;new(&quot;http://example.com&quot;))-&gt;to_abs;
</pre> <h3>fragment</h3>
<pre>  my $fragment = $url-&gt;fragment;
  $url         = $url-&gt;fragment('♥mojolicious♥');
</pre>
<p>Fragment part of this URL.</p>

<pre>  # &quot;yada&quot;
  Mojo::URL-&gt;new('http://example.com/foo?bar=baz#yada')-&gt;fragment;
</pre> <h3>host</h3>
<pre>  my $host = $url-&gt;host;
  $url     = $url-&gt;host('127.0.0.1');
</pre>
<p>Host part of this URL.</p>

<pre>  # &quot;example.com&quot;
  Mojo::URL-&gt;new('http://sri:t3st@example.com:8080/foo')-&gt;host;
</pre> <h3>port</h3>
<pre>  my $port = $url-&gt;port;
  $url     = $url-&gt;port(8080);
</pre>
<p>Port part of this URL.</p>

<pre>  # &quot;8080&quot;
  Mojo::URL-&gt;new('http://sri:t3st@example.com:8080/foo')-&gt;port;
</pre> <h3>scheme</h3>
<pre>  my $scheme = $url-&gt;scheme;
  $url       = $url-&gt;scheme('http');
</pre>
<p>Scheme part of this URL.</p>

<pre>  # &quot;http&quot;
  Mojo::URL-&gt;new('http://example.com/foo')-&gt;scheme;
</pre> <h3>userinfo</h3>
<pre>  my $info = $url-&gt;userinfo;
  $url     = $url-&gt;userinfo('root:♥');
</pre>
<p>Userinfo part of this URL.</p>

<pre>  # &quot;sri:t3st&quot;
  Mojo::URL-&gt;new('https://sri:t3st@example.com/foo')-&gt;userinfo;
</pre> <h2>METHODS</h2>
<p>Mojo::URL inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>clone</h3>
<pre>  my $url2 = $url-&gt;clone;
</pre>
<p>Return a new Mojo::URL object cloned from this URL.</p> <h3>host_port</h3>
<pre>  my $host_port = $url-&gt;host_port;
  $url          = $url-&gt;host_port('example.com:8080');
</pre>
<p>Normalized version of &quot;host&quot; and &quot;port&quot;.</p>

<pre>  # &quot;xn--n3h.net:8080&quot;
  Mojo::URL-&gt;new('http://☃.net:8080/test')-&gt;host_port;
  # &quot;example.com&quot;
  Mojo::URL-&gt;new('http://example.com/test')-&gt;host_port;
</pre> <h3>ihost</h3>
<pre>  my $ihost = $url-&gt;ihost;
  $url      = $url-&gt;ihost('xn--bcher-kva.ch');
</pre>
<p>Host part of this URL in punycode format.</p>

<pre>  # &quot;xn--n3h.net&quot;
  Mojo::URL-&gt;new('http://☃.net')-&gt;ihost;
  # &quot;example.com&quot;
  Mojo::URL-&gt;new('http://example.com')-&gt;ihost;
</pre> <h3>is_abs</h3>
<pre>  my $bool = $url-&gt;is_abs;
</pre>
<p>Check if URL is absolute.</p>

<pre>  # True
  Mojo::URL-&gt;new('http://example.com')-&gt;is_abs;
  Mojo::URL-&gt;new('http://example.com/test/index.html')-&gt;is_abs;
  # False
  Mojo::URL-&gt;new('test/index.html')-&gt;is_abs;
  Mojo::URL-&gt;new('/test/index.html')-&gt;is_abs;
  Mojo::URL-&gt;new('//example.com/test/index.html')-&gt;is_abs;
</pre> <h3>new</h3>
<pre>  my $url = Mojo::URL-&gt;new;
  my $url = Mojo::URL-&gt;new('http://127.0.0.1:3000/foo?f=b&amp;baz=2#foo');
</pre>
<p>Construct a new Mojo::URL object and &quot;parse&quot; URL if necessary.</p> <h3>parse</h3>
<pre>  $url = $url-&gt;parse('http://127.0.0.1:3000/foo/bar?fo=o&amp;baz=23#foo');
</pre>
<p>Parse relative or absolute URL.</p>

<pre>  # &quot;/test/123&quot;
  $url-&gt;parse('/test/123?foo=bar')-&gt;path;
  # &quot;example.com&quot;
  $url-&gt;parse('http://example.com/test/123?foo=bar')-&gt;host;
  # &quot;sri@example.com&quot;
  $url-&gt;parse('mailto:sri@example.com')-&gt;path;
</pre> <h3>password</h3>
<pre>  my $password = $url-&gt;password;
</pre>
<p>Password part of &quot;userinfo&quot;.</p>

<pre>  # &quot;s3cret&quot;
  Mojo::URL-&gt;new('http://isabel:s3cret@mojolicious.org')-&gt;password;
  # &quot;s:3:c:r:e:t&quot;
  Mojo::URL-&gt;new('http://isabel:s:3:c:r:e:t@mojolicious.org')-&gt;password;
</pre> <h3>path</h3>
<pre>  my $path = $url-&gt;path;
  $url     = $url-&gt;path('foo/bar');
  $url     = $url-&gt;path('/foo/bar');
  $url     = $url-&gt;path(Mojo::Path-&gt;new);
</pre>
<p>Path part of this URL, relative paths will be merged with &quot;merge&quot; in Mojo::Path, defaults to a Mojo::Path object.</p>

<pre>  # &quot;test&quot;
  Mojo::URL-&gt;new('http://example.com/test/Mojo')-&gt;path-&gt;parts-&gt;[0];
  # &quot;/test/DOM/HTML&quot;
  Mojo::URL-&gt;new('http://example.com/test/Mojo')-&gt;path-&gt;merge('DOM/HTML');
  # &quot;http://example.com/DOM/HTML&quot;
  Mojo::URL-&gt;new('http://example.com/test/Mojo')-&gt;path('/DOM/HTML');
  # &quot;http://example.com/test/DOM/HTML&quot;
  Mojo::URL-&gt;new('http://example.com/test/Mojo')-&gt;path('DOM/HTML');
  # &quot;http://example.com/test/Mojo/DOM/HTML&quot;
  Mojo::URL-&gt;new('http://example.com/test/Mojo/')-&gt;path('DOM/HTML');
</pre> <h3>path_query</h3>
<pre>  my $path_query = $url-&gt;path_query;
  $url           = $url-&gt;path_query('/foo/bar?a=1&amp;b=2');
</pre>
<p>Normalized version of &quot;path&quot; and &quot;query&quot;.</p>

<pre>  # &quot;/test?a=1&amp;b=2&quot;
  Mojo::URL-&gt;new('http://example.com/test?a=1&amp;b=2')-&gt;path_query;
  # &quot;/&quot;
  Mojo::URL-&gt;new('http://example.com/')-&gt;path_query;
</pre> <h3>protocol</h3>
<pre>  my $proto = $url-&gt;protocol;
</pre>
<p>Normalized version of &quot;scheme&quot;.</p>

<pre>  # &quot;http&quot;
  Mojo::URL-&gt;new('HtTp://example.com')-&gt;protocol;
</pre> <h3>query</h3>
<pre>  my $query = $url-&gt;query;
  $url      = $url-&gt;query({merge =&gt; 'to'});
  $url      = $url-&gt;query([append =&gt; 'with']);
  $url      = $url-&gt;query(replace =&gt; 'with');
  $url      = $url-&gt;query('a=1&amp;b=2');
  $url      = $url-&gt;query(Mojo::Parameters-&gt;new);
</pre>
<p>Query part of this URL, key/value pairs in an array reference will be appended with &quot;append&quot; in Mojo::Parameters, and key/value pairs in a hash reference merged with &quot;merge&quot; in Mojo::Parameters, defaults to a Mojo::Parameters object.</p>

<pre>  # &quot;2&quot;
  Mojo::URL-&gt;new('http://example.com?a=1&amp;b=2')-&gt;query-&gt;param('b');
  # &quot;a=2&amp;b=2&amp;c=3&quot;
  Mojo::URL-&gt;new('http://example.com?a=1&amp;b=2')-&gt;query-&gt;merge(a =&gt; 2, c =&gt; 3);
  # &quot;http://example.com?a=2&amp;c=3&quot;
  Mojo::URL-&gt;new('http://example.com?a=1&amp;b=2')-&gt;query(a =&gt; 2, c =&gt; 3);
  # &quot;http://example.com?a=2&amp;a=3&quot;
  Mojo::URL-&gt;new('http://example.com?a=1&amp;b=2')-&gt;query(a =&gt; [2, 3]);
  # &quot;http://example.com?a=2&amp;b=2&amp;c=3&quot;
  Mojo::URL-&gt;new('http://example.com?a=1&amp;b=2')-&gt;query({a =&gt; 2, c =&gt; 3});
  # &quot;http://example.com?b=2&quot;
  Mojo::URL-&gt;new('http://example.com?a=1&amp;b=2')-&gt;query({a =&gt; undef});
  # &quot;http://example.com?a=1&amp;b=2&amp;a=2&amp;c=3&quot;
  Mojo::URL-&gt;new('http://example.com?a=1&amp;b=2')-&gt;query([a =&gt; 2, c =&gt; 3]);
</pre> <h3>to_abs</h3>
<pre>  my $abs = $url-&gt;to_abs;
  my $abs = $url-&gt;to_abs(Mojo::URL-&gt;new('http://example.com/foo'));
</pre>
<p>Return a new Mojo::URL object cloned from this relative URL and turn it into an absolute one using &quot;base&quot; or provided base URL.</p>

<pre>  # &quot;http://example.com/foo/baz.xml?test=123&quot;
  Mojo::URL-&gt;new('baz.xml?test=123')
    -&gt;to_abs(Mojo::URL-&gt;new('http://example.com/foo/bar.html'));
  # &quot;http://example.com/baz.xml?test=123&quot;
  Mojo::URL-&gt;new('/baz.xml?test=123')
    -&gt;to_abs(Mojo::URL-&gt;new('http://example.com/foo/bar.html'));
  # &quot;http://example.com/foo/baz.xml?test=123&quot;
  Mojo::URL-&gt;new('//example.com/foo/baz.xml?test=123')
    -&gt;to_abs(Mojo::URL-&gt;new('http://example.com/foo/bar.html'));
</pre> <h3>to_string</h3>
<pre>  my $str = $url-&gt;to_string;
</pre>
<p>Turn URL into a string. Note that &quot;userinfo&quot; will not be included for security reasons.</p>

<pre>  # &quot;http://mojolicious.org&quot;
  Mojo::URL-&gt;new-&gt;scheme('http')-&gt;host('mojolicious.org')-&gt;to_string;
  # &quot;http://mojolicious.org&quot;
  Mojo::URL-&gt;new('http://daniel:s3cret@mojolicious.org')-&gt;to_string;
</pre> <h3>to_unsafe_string</h3>
<pre>  my $str = $url-&gt;to_unsafe_string;
</pre>
<p>Same as &quot;to_string&quot;, but includes &quot;userinfo&quot;.</p>

<pre>  # &quot;http://daniel:s3cret@mojolicious.org&quot;
  Mojo::URL-&gt;new('http://daniel:s3cret@mojolicious.org')-&gt;to_unsafe_string;
</pre> <h3>username</h3>
<pre>  my $username = $url-&gt;username;
</pre>
<p>Username part of &quot;userinfo&quot;.</p>

<pre>  # &quot;isabel&quot;
  Mojo::URL-&gt;new('http://isabel:s3cret@mojolicious.org')-&gt;username;
</pre> <h2>OPERATORS</h2>
<p>Mojo::URL overloads the following operators.</p> <h3>bool</h3>
<pre>  my $bool = !!$url;
</pre>
<p>Always true.</p> <h3>stringify</h3>
<pre>  my $str = &quot;$url&quot;;
</pre>
<p>Alias for &quot;to_string&quot;.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
