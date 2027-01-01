---
title: "Mojolicious::Routes::Match(3)"
name: "mojolicious-routes-match"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-routes-match/"
description: "Mojolicious::Routes::Match – Find routes"
---

<p>Mojolicious::Routes::Match – Find routes</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojolicious::Controller;
  use Mojolicious::Routes;
  use Mojolicious::Routes::Match;
  # Routes
  my $r = Mojolicious::Routes-&gt;new;
  $r-&gt;get('/user/:id');
  $r-&gt;put('/user/:id');
  # Match
  my $c = Mojolicious::Controller-&gt;new;
  my $match = Mojolicious::Routes::Match-&gt;new(root =&gt; $r);
  $match-&gt;find($c =&gt; {method =&gt; 'PUT', path =&gt; '/user/23'});
  say $match-&gt;stack-&gt;[0]{id};
  # Render
  say $match-&gt;path_for-&gt;{path};
  say $match-&gt;path_for(id =&gt; 24)-&gt;{path};</code></pre><h2>DESCRIPTION</h2>
<p>Mojolicious::Routes::Match finds routes in Mojolicious::Routes structures.</p> <h2>ATTRIBUTES</h2>
<p>Mojolicious::Routes::Match implements the following attributes.</p> <h3>endpoint</h3>
<pre>  my $route = $match-&gt;endpoint;
  $match    = $match-&gt;endpoint(Mojolicious::Routes::Route-&gt;new);
</pre>
<p>The route endpoint that matched, usually a Mojolicious::Routes::Route object.</p> <h3>position</h3>
<pre>  my $position = $match-&gt;position;
  $match       = $match-&gt;position(2);
</pre>
<p>Current position on the &quot;stack&quot;, defaults to 0.</p> <h3>root</h3>
<pre>  my $root = $match-&gt;root;
  $match   = $match-&gt;root(Mojolicious::Routes-&gt;new);
</pre>
<p>The root of the route structure, usually a Mojolicious::Routes object.</p> <h3>stack</h3>
<pre>  my $stack = $match-&gt;stack;
  $match    = $match-&gt;stack([{action =&gt; 'foo'}, {action =&gt; 'bar'}]);
</pre>
<p>Captured parameters with nesting history.</p> <h2>METHODS</h2>
<p>Mojolicious::Routes::Match inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>find</h3>
<pre>  $match-&gt;find(Mojolicious::Controller-&gt;new, {method =&gt; 'GET', path =&gt; '/'});
</pre>
<p>Match controller and options against &quot;root&quot; to find an appropriate &quot;endpoint&quot;.</p> <h3>path_for</h3>
<pre>  my $info = $match-&gt;path_for;
  my $info = $match-&gt;path_for(foo =&gt; 'bar');
  my $info = $match-&gt;path_for({foo =&gt; 'bar'});
  my $info = $match-&gt;path_for('named');
  my $info = $match-&gt;path_for('named', foo =&gt; 'bar');
  my $info = $match-&gt;path_for('named', {foo =&gt; 'bar'});
</pre>
<p>Render matching route with parameters into path.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
