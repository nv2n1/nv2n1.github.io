---
title: "Mojolicious::Routes::Pattern(3)"
name: "mojolicious-routes-pattern"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-routes-pattern/"
description: "Mojolicious::Routes::Pattern – Route pattern"
---

<p>Mojolicious::Routes::Pattern – Route pattern</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojolicious::Routes::Pattern;
  # Create pattern
  my $pattern = Mojolicious::Routes::Pattern-&gt;new('/test/:name');
  # Match routes
  my $captures = $pattern-&gt;match('/test/sebastian');
  say $captures-&gt;{name};</code></pre><h2>DESCRIPTION</h2>
<p>Mojolicious::Routes::Pattern is the core of Mojolicious::Routes.</p> <h2>ATTRIBUTES</h2>
<p>Mojolicious::Routes::Pattern implements the following attributes.</p> <h3>constraints</h3>
<pre>  my $constraints = $pattern-&gt;constraints;
  $pattern        = $pattern-&gt;constraints({foo =&gt; qr/\w+/});
</pre>
<p>Regular expression constraints.</p> <h3>defaults</h3>
<pre>  my $defaults = $pattern-&gt;defaults;
  $pattern     = $pattern-&gt;defaults({foo =&gt; 'bar'});
</pre>
<p>Default parameters.</p> <h3>placeholder_start</h3>
<pre>  my $start = $pattern-&gt;placeholder_start;
  $pattern  = $pattern-&gt;placeholder_start(':');
</pre>
<p>Character indicating a placeholder, defaults to &quot;:&quot;.</p> <h3>placeholders</h3>
<pre>  my $placeholders = $pattern-&gt;placeholders;
  $pattern         = $pattern-&gt;placeholders(['foo', 'bar']);
</pre>
<p>Placeholder names.</p> <h3>quote_end</h3>
<pre>  my $end  = $pattern-&gt;quote_end;
  $pattern = $pattern-&gt;quote_end('}');
</pre>
<p>Character indicating the end of a quoted placeholder, defaults to &quot;&gt;&quot;.</p> <h3>quote_start</h3>
<pre>  my $start = $pattern-&gt;quote_start;
  $pattern  = $pattern-&gt;quote_start('{');
</pre>
<p>Character indicating the start of a quoted placeholder, defaults to &quot;&lt;&quot;.</p> <h3>regex</h3>
<pre>  my $regex = $pattern-&gt;regex;
  $pattern  = $pattern-&gt;regex($regex);
</pre>
<p>Pattern in compiled regular expression form.</p> <h3>relaxed_start</h3>
<pre>  my $start = $pattern-&gt;relaxed_start;
  $pattern  = $pattern-&gt;relaxed_start('*');
</pre>
<p>Character indicating a relaxed placeholder, defaults to &quot;#&quot;.</p> <h3>tree</h3>
<pre>  my $tree = $pattern-&gt;tree;
  $pattern = $pattern-&gt;tree([['text', '/foo']]);
</pre>
<p>Pattern in parsed form. Note that this structure should only be used very carefully since it is very dynamic.</p> <h3>type_start</h3>
<pre>  my $start = $pattern-&gt;type_start;
  $pattern  = $pattern-&gt;type_start('|');
</pre>
<p>Character indicating the start of a placeholder type, defaults to &quot;:&quot;.</p> <h3>types</h3>
<pre>  my $types = $pattern-&gt;types;
  $pattern  = $pattern-&gt;types({int =&gt; qr/[0-9]+/});
</pre>
<p>Placeholder types.</p> <h3>unparsed</h3>
<pre>  my $unparsed = $pattern-&gt;unparsed;
  $pattern     = $pattern-&gt;unparsed('/:foo/:bar');
</pre>
<p>Raw unparsed pattern.</p> <h3>wildcard_start</h3>
<pre>  my $start = $pattern-&gt;wildcard_start;
  $pattern  = $pattern-&gt;wildcard_start('*');
</pre>
<p>Character indicating the start of a wildcard placeholder, defaults to &quot;*&quot;.</p> <h2>METHODS</h2>
<p>Mojolicious::Routes::Pattern inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>match</h3>
<pre>  my $captures = $pattern-&gt;match('/foo/bar');
  my $captures = $pattern-&gt;match('/foo/bar', 1);
</pre>
<p>Match pattern against entire path, format detection is disabled by default.</p> <h3>match_partial</h3>
<pre>  my $captures = $pattern-&gt;match_partial(\$path);
  my $captures = $pattern-&gt;match_partial(\$path, 1);
</pre>
<p>Match pattern against path and remove matching parts, format detection is disabled by default.</p> <h3>new</h3>
<pre>  my $pattern = Mojolicious::Routes::Pattern-&gt;new;
  my $pattern = Mojolicious::Routes::Pattern-&gt;new('/users/:id');
  my $pattern = Mojolicious::Routes::Pattern-&gt;new('/user/:id', id =&gt; qr/\d+/);
  my $pattern = Mojolicious::Routes::Pattern-&gt;new(format =&gt; ['json', 'yaml']);
</pre>
<p>Construct a new Mojolicious::Routes::Pattern object and &quot;parse&quot; pattern if necessary.</p> <h3>parse</h3>
<pre>  $pattern = $pattern-&gt;parse('/user/:id');
  $pattern = $pattern-&gt;parse('/user/:id', id=&gt; qr/\d+/);
  $pattern = $pattern-&gt;parse(format =&gt; ['json', 'yaml']);
</pre>
<p>Parse pattern.</p> <h3>render</h3>
<pre>  my $path = $pattern-&gt;render({id =&gt; 24});
  my $path = $pattern-&gt;render({id =&gt; 24}, 1);
</pre>
<p>Render pattern into a path with parameters, format rendering is disabled by default.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
