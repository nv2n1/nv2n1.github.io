---
title: "Mojo::Path(3)"
name: "mojo-path"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-path/"
description: "Mojo::Path – Path"
---

<p>Mojo::Path – Path</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::Path;
  # Parse
  my $path = Mojo::Path-&gt;new('/foo%2Fbar%3B/baz.html');
  say $path-&gt;[0];
  # Build
  my $path = Mojo::Path-&gt;new('/i/♥');
  push @$path, 'mojolicious';
  say "$path";</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::Path is a container for paths used by Mojo::URL, based on RFC 3986 &lt;https://tools.ietf.org/html/rfc3986&gt;.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::Path implements the following attributes.</p> <h3>charset</h3>
<pre>  my $charset = $path-&gt;charset;
  $path       = $path-&gt;charset('UTF-8');
</pre>
<p>Charset used for encoding and decoding, defaults to &quot;UTF-8&quot;.</p>

<pre>  # Disable encoding and decoding
  $path-&gt;charset(undef);
</pre> <h2>METHODS</h2>
<p>Mojo::Path inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>canonicalize</h3>
<pre>  $path = $path-&gt;canonicalize;
</pre>
<p>Canonicalize path by resolving &quot;.&quot; and &quot;..&quot;, in addition &quot;...&quot; will be treated as &quot;.&quot; to protect from path traversal attacks.</p>

<pre>  # &quot;/foo/baz&quot;
  Mojo::Path-&gt;new('/foo/./bar/../baz')-&gt;canonicalize;
  # &quot;/../baz&quot;
  Mojo::Path-&gt;new('/foo/../bar/../../baz')-&gt;canonicalize;
  # &quot;/foo/bar&quot;
  Mojo::Path-&gt;new('/foo/.../bar')-&gt;canonicalize;
</pre> <h3>clone</h3>
<pre>  my $clone = $path-&gt;clone;
</pre>
<p>Return a new Mojo::Path object cloned from this path.</p> <h3>contains</h3>
<pre>  my $bool = $path-&gt;contains('/i/♥/mojolicious');
</pre>
<p>Check if path contains given prefix.</p>

<pre>  # True
  Mojo::Path-&gt;new('/foo/bar')-&gt;contains('/');
  Mojo::Path-&gt;new('/foo/bar')-&gt;contains('/foo');
  Mojo::Path-&gt;new('/foo/bar')-&gt;contains('/foo/bar');
  # False
  Mojo::Path-&gt;new('/foo/bar')-&gt;contains('/f');
  Mojo::Path-&gt;new('/foo/bar')-&gt;contains('/bar');
  Mojo::Path-&gt;new('/foo/bar')-&gt;contains('/whatever');
</pre> <h3>leading_slash</h3>
<pre>  my $bool = $path-&gt;leading_slash;
  $path    = $path-&gt;leading_slash($bool);
</pre>
<p>Path has a leading slash. Note that this method will normalize the path and that %2F will be treated as &quot;/&quot; for security reasons.</p>

<pre>  # &quot;/foo/bar&quot;
  Mojo::Path-&gt;new('foo/bar')-&gt;leading_slash(1);
  # &quot;foo/bar&quot;
  Mojo::Path-&gt;new('/foo/bar')-&gt;leading_slash(0);
</pre> <h3>merge</h3>
<pre>  $path = $path-&gt;merge('/foo/bar');
  $path = $path-&gt;merge('foo/bar');
  $path = $path-&gt;merge(Mojo::Path-&gt;new);
</pre>
<p>Merge paths. Note that this method will normalize both paths if necessary and that %2F will be treated as &quot;/&quot; for security reasons.</p>

<pre>  # &quot;/baz/yada&quot;
  Mojo::Path-&gt;new('/foo/bar')-&gt;merge('/baz/yada');
  # &quot;/foo/baz/yada&quot;
  Mojo::Path-&gt;new('/foo/bar')-&gt;merge('baz/yada');
  # &quot;/foo/bar/baz/yada&quot;
  Mojo::Path-&gt;new('/foo/bar/')-&gt;merge('baz/yada');
</pre> <h3>new</h3>
<pre>  my $path = Mojo::Path-&gt;new;
  my $path = Mojo::Path-&gt;new('/foo%2Fbar%3B/baz.html');
</pre>
<p>Construct a new Mojo::Path object and &quot;parse&quot; path if necessary.</p> <h3>parse</h3>
<pre>  $path = $path-&gt;parse('/foo%2Fbar%3B/baz.html');
</pre>
<p>Parse path.</p> <h3>to_abs_string</h3>
<pre>  my $str = $path-&gt;to_abs_string;
</pre>
<p>Turn path into an absolute string.</p>

<pre>  # &quot;/i/%E2%99%A5/mojolicious&quot;
  Mojo::Path-&gt;new('/i/%E2%99%A5/mojolicious')-&gt;to_abs_string;
  Mojo::Path-&gt;new('i/%E2%99%A5/mojolicious')-&gt;to_abs_string;
</pre> <h3>parts</h3>
<pre>  my $parts = $path-&gt;parts;
  $path     = $path-&gt;parts([qw(foo bar baz)]);
</pre>
<p>The path parts. Note that this method will normalize the path and that %2F will be treated as &quot;/&quot; for security reasons.</p>

<pre>  # Part with slash
  push @{$path-&gt;parts}, 'foo/bar';
</pre> <h3>to_dir</h3>
<pre>  my $dir = $route-&gt;to_dir;
</pre>
<p>Clone path and remove everything after the right-most slash.</p>

<pre>  # &quot;/i/%E2%99%A5/&quot;
  Mojo::Path-&gt;new('/i/%E2%99%A5/mojolicious')-&gt;to_dir-&gt;to_abs_string;
  # &quot;i/%E2%99%A5/&quot;
  Mojo::Path-&gt;new('i/%E2%99%A5/mojolicious')-&gt;to_dir-&gt;to_abs_string;
</pre> <h3>to_route</h3>
<pre>  my $route = $path-&gt;to_route;
</pre>
<p>Turn path into a route.</p>

<pre>  # &quot;/i/♥/mojolicious&quot;
  Mojo::Path-&gt;new('/i/%E2%99%A5/mojolicious')-&gt;to_route;
  Mojo::Path-&gt;new('i/%E2%99%A5/mojolicious')-&gt;to_route;
</pre> <h3>to_string</h3>
<pre>  my $str = $path-&gt;to_string;
</pre>
<p>Turn path into a string.</p>

<pre>  # &quot;/i/%E2%99%A5/mojolicious&quot;
  Mojo::Path-&gt;new('/i/%E2%99%A5/mojolicious')-&gt;to_string;
  # &quot;i/%E2%99%A5/mojolicious&quot;
  Mojo::Path-&gt;new('i/%E2%99%A5/mojolicious')-&gt;to_string;
</pre> <h3>trailing_slash</h3>
<pre>  my $bool = $path-&gt;trailing_slash;
  $path    = $path-&gt;trailing_slash($bool);
</pre>
<p>Path has a trailing slash. Note that this method will normalize the path and that %2F will be treated as &quot;/&quot; for security reasons.</p>

<pre>  # &quot;/foo/bar/&quot;
  Mojo::Path-&gt;new('/foo/bar')-&gt;trailing_slash(1);
  # &quot;/foo/bar&quot;
  Mojo::Path-&gt;new('/foo/bar/')-&gt;trailing_slash(0);
</pre> <h2>OPERATORS</h2>
<p>Mojo::Path overloads the following operators.</p> <h3>array</h3>
<pre>  my @parts = @$path;
</pre>
<p>Alias for &quot;parts&quot;. Note that this will normalize the path and that %2F will be treated as &quot;/&quot; for security reasons.</p>

<pre>  say $path-&gt;[0];
  say for @$path;
</pre> <h3>bool</h3>
<pre>  my $bool = !!$path;
</pre>
<p>Always true.</p> <h3>stringify</h3>
<pre>  my $str = &quot;$path&quot;;
</pre>
<p>Alias for &quot;to_string&quot;.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
