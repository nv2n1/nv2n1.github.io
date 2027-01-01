---
title: "Mojo::JSON::Pointer(3)"
name: "mojo-json-pointer"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-json-pointer/"
description: "Mojo::JSON::Pointer – JSON Pointers"
---

<p>Mojo::JSON::Pointer – JSON Pointers</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::JSON::Pointer;
  my $pointer = Mojo::JSON::Pointer-&gt;new({foo =&gt; [23, 'bar']});
  say $pointer-&gt;get('/foo/1');
  say 'Contains "/foo".' if $pointer-&gt;contains('/foo');</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::JSON::Pointer is an implementation of RFC 6901 &lt;https://tools.ietf.org/html/rfc6901&gt;.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::JSON::Pointer implements the following attributes.</p> <h3>data</h3>
<pre>  my $data = $pointer-&gt;data;
  $pointer = $pointer-&gt;data({foo =&gt; 'bar'});
</pre>
<p>Data structure to be processed.</p> <h2>METHODS</h2>
<p>Mojo::JSON::Pointer inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>contains</h3>
<pre>  my $bool = $pointer-&gt;contains('/foo/1');
</pre>
<p>Check if &quot;data&quot; contains a value that can be identified with the given JSON Pointer.</p>

<pre>  # True
  Mojo::JSON::Pointer-&gt;new('just a string')-&gt;contains('');
  Mojo::JSON::Pointer-&gt;new({'♥' =&gt; 'mojolicious'})-&gt;contains('/♥');
  Mojo::JSON::Pointer-&gt;new({foo =&gt; 'bar', baz =&gt; [4, 5]})-&gt;contains('/foo');
  Mojo::JSON::Pointer-&gt;new({foo =&gt; 'bar', baz =&gt; [4, 5]})-&gt;contains('/baz/1');
  # False
  Mojo::JSON::Pointer-&gt;new({'♥' =&gt; 'mojolicious'})-&gt;contains('/☃');
  Mojo::JSON::Pointer-&gt;new({foo =&gt; 'bar', baz =&gt; [4, 5]})-&gt;contains('/bar');
  Mojo::JSON::Pointer-&gt;new({foo =&gt; 'bar', baz =&gt; [4, 5]})-&gt;contains('/baz/9');
</pre> <h3>get</h3>
<pre>  my $value = $pointer-&gt;get('/foo/bar');
</pre>
<p>Extract value from &quot;data&quot; identified by the given JSON Pointer.</p>

<pre>  # &quot;just a string&quot;
  Mojo::JSON::Pointer-&gt;new('just a string')-&gt;get('');
  # &quot;mojolicious&quot;
  Mojo::JSON::Pointer-&gt;new({'♥' =&gt; 'mojolicious'})-&gt;get('/♥');
  # &quot;bar&quot;
  Mojo::JSON::Pointer-&gt;new({foo =&gt; 'bar', baz =&gt; [4, 5, 6]})-&gt;get('/foo');
  # &quot;4&quot;
  Mojo::JSON::Pointer-&gt;new({foo =&gt; 'bar', baz =&gt; [4, 5, 6]})-&gt;get('/baz/0');
  # &quot;6&quot;
  Mojo::JSON::Pointer-&gt;new({foo =&gt; 'bar', baz =&gt; [4, 5, 6]})-&gt;get('/baz/2');
</pre> <h3>new</h3>
<pre>  my $pointer = Mojo::JSON::Pointer-&gt;new;
  my $pointer = Mojo::JSON::Pointer-&gt;new({foo =&gt; 'bar'});
</pre>
<p>Build new Mojo::JSON::Pointer object.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
