---
title: "Mojo::Parameters(3)"
name: "mojo-parameters"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-parameters/"
description: "Mojo::Parameters – Parameters"
---

<p>Mojo::Parameters – Parameters</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::Parameters;
  # Parse
  my $params = Mojo::Parameters-&gt;new('foo=bar&amp;baz=23');
  say $params-&gt;param('baz');
  # Build
  my $params = Mojo::Parameters-&gt;new(foo =&gt; 'bar', baz =&gt; 23);
  push @$params, i =&gt; '♥ mojolicious';
  say "$params";</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::Parameters is a container for form parameters used by Mojo::URL, based on RFC 3986 &lt;https://tools.ietf.org/html/rfc3986&gt; and the HTML Living Standard &lt;https://html.spec.whatwg.org&gt;.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::Parameters implements the following attributes.</p> <h3>charset</h3>
<pre>  my $charset = $params-&gt;charset;
  $params     = $params-&gt;charset('UTF-8');
</pre>
<p>Charset used for encoding and decoding parameters, defaults to &quot;UTF-8&quot;.</p>

<pre>  # Disable encoding and decoding
  $params-&gt;charset(undef);
</pre> <h2>METHODS</h2>
<p>Mojo::Parameters inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>append</h3>
<pre>  $params = $params-&gt;append(foo =&gt; 'ba&amp;r');
  $params = $params-&gt;append(foo =&gt; ['ba&amp;r', 'baz']);
  $params = $params-&gt;append(foo =&gt; ['bar', 'baz'], bar =&gt; 23);
  $params = $params-&gt;append(Mojo::Parameters-&gt;new);
</pre>
<p>Append parameters. Note that this method will normalize the parameters.</p>

<pre>  # &quot;foo=bar&amp;foo=baz&quot;
  Mojo::Parameters-&gt;new('foo=bar')-&gt;append(Mojo::Parameters-&gt;new('foo=baz'));
  # &quot;foo=bar&amp;foo=baz&quot;
  Mojo::Parameters-&gt;new('foo=bar')-&gt;append(foo =&gt; 'baz');
  # &quot;foo=bar&amp;foo=baz&amp;foo=yada&quot;
  Mojo::Parameters-&gt;new('foo=bar')-&gt;append(foo =&gt; ['baz', 'yada']);
  # &quot;foo=bar&amp;foo=baz&amp;foo=yada&amp;bar=23&quot;
  Mojo::Parameters-&gt;new('foo=bar')-&gt;append(foo =&gt; ['baz', 'yada'], bar =&gt; 23);
</pre> <h3>clone</h3>
<pre>  my $params2 = $params-&gt;clone;
</pre>
<p>Return a new Mojo::Parameters object cloned from these parameters.</p> <h3>every_param</h3>
<pre>  my $values = $params-&gt;every_param('foo');
</pre>
<p>Similar to &quot;param&quot;, but returns all values sharing the same name as an array reference. Note that this method will normalize the parameters.</p>

<pre>  # Get first value
  say $params-&gt;every_param('foo')-&gt;[0];
</pre> <h3>merge</h3>
<pre>  $params = $params-&gt;merge(foo =&gt; 'ba&amp;r');
  $params = $params-&gt;merge(foo =&gt; ['ba&amp;r', 'baz']);
  $params = $params-&gt;merge(foo =&gt; ['bar', 'baz'], bar =&gt; 23);
  $params = $params-&gt;merge(Mojo::Parameters-&gt;new);
</pre>
<p>Merge parameters. Note that this method will normalize the parameters.</p>

<pre>  # &quot;foo=baz&quot;
  Mojo::Parameters-&gt;new('foo=bar')-&gt;merge(Mojo::Parameters-&gt;new('foo=baz'));
  # &quot;yada=yada&amp;foo=baz&quot;
  Mojo::Parameters-&gt;new('foo=bar&amp;yada=yada')-&gt;merge(foo =&gt; 'baz');
  # &quot;yada=yada&quot;
  Mojo::Parameters-&gt;new('foo=bar&amp;yada=yada')-&gt;merge(foo =&gt; undef);
</pre> <h3>names</h3>
<pre>  my $names = $params-&gt;names;
</pre>
<p>Return an array reference with all parameter names.</p>

<pre>  # Names of all parameters
  say for @{$params-&gt;names};
</pre> <h3>new</h3>
<pre>  my $params = Mojo::Parameters-&gt;new;
  my $params = Mojo::Parameters-&gt;new('foo=b%3Bar&amp;baz=23');
  my $params = Mojo::Parameters-&gt;new(foo =&gt; 'b&amp;ar');
  my $params = Mojo::Parameters-&gt;new(foo =&gt; ['ba&amp;r', 'baz']);
  my $params = Mojo::Parameters-&gt;new(foo =&gt; ['bar', 'baz'], bar =&gt; 23);
</pre>
<p>Construct a new Mojo::Parameters object and &quot;parse&quot; parameters if necessary.</p> <h3>pairs</h3>
<pre>  my $array = $params-&gt;pairs;
  $params   = $params-&gt;pairs([foo =&gt; 'b&amp;ar', baz =&gt; 23]);
</pre>
<p>Parsed parameter pairs. Note that this method will normalize the parameters.</p>

<pre>  # Remove all parameters
  $params-&gt;pairs([]);
</pre> <h3>param</h3>
<pre>  my $value = $params-&gt;param('foo');
  $params   = $params-&gt;param(foo =&gt; 'ba&amp;r');
  $params   = $params-&gt;param(foo =&gt; qw(ba&amp;r baz));
  $params   = $params-&gt;param(foo =&gt; ['ba;r', 'baz']);
</pre>
<p>Access parameter values. If there are multiple values sharing the same name, and you want to access more than just the last one, you can use &quot;every_param&quot;. Note that this method will normalize the parameters.</p> <h3>parse</h3>
<pre>  $params = $params-&gt;parse('foo=b%3Bar&amp;baz=23');
</pre>
<p>Parse parameters.</p> <h3>remove</h3>
<pre>  $params = $params-&gt;remove('foo');
</pre>
<p>Remove parameters. Note that this method will normalize the parameters.</p>

<pre>  # &quot;bar=yada&quot;
  Mojo::Parameters-&gt;new('foo=bar&amp;foo=baz&amp;bar=yada')-&gt;remove('foo');
</pre> <h3>to_hash</h3>
<pre>  my $hash = $params-&gt;to_hash;
</pre>
<p>Turn parameters into a hash reference. Note that this method will normalize the parameters.</p>

<pre>  # &quot;baz&quot;
  Mojo::Parameters-&gt;new('foo=bar&amp;foo=baz')-&gt;to_hash-&gt;{foo}[1];
</pre> <h3>to_string</h3>
<pre>  my $str = $params-&gt;to_string;
</pre>
<p>Turn parameters into a string.</p>

<pre>  # &quot;foo=bar&amp;baz=23&quot;
  Mojo::Parameters-&gt;new-&gt;pairs([foo =&gt; 'bar', baz =&gt; 23])-&gt;to_string;
</pre> <h2>OPERATORS</h2>
<p>Mojo::Parameters overloads the following operators.</p> <h3>array</h3>
<pre>  my @pairs = @$params;
</pre>
<p>Alias for &quot;pairs&quot;. Note that this will normalize the parameters.</p>

<pre>  say $params-&gt;[0];
  say for @$params;
</pre> <h3>bool</h3>
<pre>  my $bool = !!$params;
</pre>
<p>Always true.</p> <h3>stringify</h3>
<pre>  my $str = &quot;$params&quot;;
</pre>
<p>Alias for &quot;to_string&quot;.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
