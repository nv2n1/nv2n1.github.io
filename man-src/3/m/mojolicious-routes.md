---
title: "Mojolicious::Routes(3)"
name: "mojolicious-routes"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-routes/"
description: "Mojolicious::Routes – Always find your destination with routes"
---

<p>Mojolicious::Routes – Always find your destination with routes</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojolicious::Routes;
  # Simple route
  my $r = Mojolicious::Routes-&gt;new;
  $r-&gt;any('/')-&gt;to(controller =&gt; 'blog', action =&gt; 'welcome');
  # More advanced routes
  my $blog = $r-&gt;under('/blog');
  $blog-&gt;get('/list')-&gt;to('blog#list');
  $blog-&gt;get('/:id' =&gt; [id =&gt; qr/\d+/])-&gt;to('blog#show', id =&gt; 23);
  $blog-&gt;patch(sub ($c) { $c-&gt;render(text =&gt; 'Go away!', status =&gt; 405) });</code></pre><h2>DESCRIPTION</h2>
<p>Mojolicious::Routes is the core of the Mojolicious web framework.</p>
<p>See Mojolicious::Guides::Routing for more.</p> <h2>TYPES</h2>
<p>These placeholder types are available by default.</p> <h3>num</h3>
<pre>  $r-&gt;get('/article/&lt;id:num&gt;');
</pre>
<p>Placeholder value needs to be a non-fractional number, similar to the regular expression &quot;([0-9]+)&quot;.</p> <h2>ATTRIBUTES</h2>
<p>Mojolicious::Routes inherits all attributes from Mojolicious::Routes::Route and implements the following new ones.</p> <h3>base_classes</h3>
<pre>  my $classes = $r-&gt;base_classes;
  $r          = $r-&gt;base_classes(['MyApp::Controller']);
</pre>
<p>Base classes used to identify controllers, defaults to Mojolicious::Controller and Mojolicious.</p> <h3>cache</h3>
<pre>  my $cache = $r-&gt;cache;
  $r        = $r-&gt;cache(Mojo::Cache-&gt;new);
</pre>
<p>Routing cache, defaults to a Mojo::Cache object.</p> <h3>conditions</h3>
<pre>  my $conditions = $r-&gt;conditions;
  $r             = $r-&gt;conditions({foo =&gt; sub {...}});
</pre>
<p>Contains all available conditions.</p> <h3>namespaces</h3>
<pre>  my $namespaces = $r-&gt;namespaces;
  $r             = $r-&gt;namespaces(['MyApp::Controller', 'MyApp']);
</pre>
<p>Namespaces to load controllers from.</p>

<pre>  # Add another namespace to load controllers from
  push @{$r-&gt;namespaces}, 'MyApp::MyController';
</pre> <h3>shortcuts</h3>
<pre>  my $shortcuts = $r-&gt;shortcuts;
  $r            = $r-&gt;shortcuts({foo =&gt; sub {...}});
</pre>
<p>Contains all available shortcuts.</p> <h3>types</h3>
<pre>  my $types = $r-&gt;types;
  $r        = $r-&gt;types({lower =&gt; qr/[a-z]+/});
</pre>
<p>Registered placeholder types, by default only &quot;num&quot; is already defined.</p> <h2>METHODS</h2>
<p>Mojolicious::Routes inherits all methods from Mojolicious::Routes::Route and implements the following new ones.</p> <h3>add_condition</h3>
<pre>  $r = $r-&gt;add_condition(foo =&gt; sub ($route, $c, $captures, $arg) {...});
</pre>
<p>Register a condition.</p>

<pre>  $r-&gt;add_condition(foo =&gt; sub ($route, $c, $captures, $arg) {
    ...
    return 1;
  });
</pre> <h3>add_shortcut</h3>
<pre>  $r = $r-&gt;add_shortcut(foo =&gt; sub ($route, @args) {...});
</pre>
<p>Register a shortcut.</p>

<pre>  $r-&gt;add_shortcut(foo =&gt; sub ($route, @args) {...});
</pre> <h3>add_type</h3>
<pre>  $r = $r-&gt;add_type(foo =&gt; qr/\w+/);
  $r = $r-&gt;add_type(foo =&gt; ['bar', 'baz']);
</pre>
<p>Register a placeholder type.</p>

<pre>  $r-&gt;add_type(lower =&gt; qr/[a-z]+/);
</pre> <h3>continue</h3>
<pre>  $r-&gt;continue(Mojolicious::Controller-&gt;new);
</pre>
<p>Continue dispatch chain and emit the hook &quot;around_action&quot; in Mojolicious for every action.</p> <h3>dispatch</h3>
<pre>  my $bool = $r-&gt;dispatch(Mojolicious::Controller-&gt;new);
</pre>
<p>Match routes with &quot;match&quot; and dispatch with &quot;continue&quot;.</p> <h3>lookup</h3>
<pre>  my $route = $r-&gt;lookup('foo');
</pre>
<p>Find route by name with &quot;find&quot; in Mojolicious::Routes::Route and cache all results for future lookups.</p> <h3>match</h3>
<pre>  $r-&gt;match(Mojolicious::Controller-&gt;new);
</pre>
<p>Match routes with Mojolicious::Routes::Match.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
