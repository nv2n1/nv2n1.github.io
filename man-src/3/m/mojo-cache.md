---
title: "Mojo::Cache(3)"
name: "mojo-cache"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-cache/"
description: "Mojo::Cache – Naive in-memory cache"
---

<p>Mojo::Cache – Naive in-memory cache</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::Cache;
  my $cache = Mojo::Cache-&gt;new(max_keys =&gt; 50);
  $cache-&gt;set(foo =&gt; 'bar');
  my $foo = $cache-&gt;get('foo');</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::Cache is a naive in-memory cache with size limits.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::Cache implements the following attributes.</p> <h3>max_keys</h3>
<pre>  my $max = $cache-&gt;max_keys;
  $cache  = $cache-&gt;max_keys(50);
</pre>
<p>Maximum number of cache keys, defaults to 100. Setting the value to 0 will disable caching.</p> <h2>METHODS</h2>
<p>Mojo::Cache inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>get</h3>
<pre>  my $value = $cache-&gt;get('foo');
</pre>
<p>Get cached value.</p> <h3>set</h3>
<pre>  $cache = $cache-&gt;set(foo =&gt; 'bar');
</pre>
<p>Set cached value.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
