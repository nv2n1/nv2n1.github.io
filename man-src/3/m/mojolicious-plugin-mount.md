---
title: "Mojolicious::Plugin::Mount(3)"
name: "mojolicious-plugin-mount"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-plugin-mount/"
description: "Mojolicious::Plugin::Mount – Application mount plugin"
---

<p>Mojolicious::Plugin::Mount – Application mount plugin</p> <h2>SYNOPSIS</h2>
<pre><code>  # Mojolicious
  my $route = $app-&gt;plugin(Mount =&gt; {'/prefix' =&gt; '/home/sri/foo/script/foo'});
  # Mojolicious::Lite
  my $route = plugin Mount =&gt; {'/prefix' =&gt; '/home/sri/myapp.pl'};
  # Adjust the generated route and mounted application
  my $example = plugin Mount =&gt; {'/example' =&gt; '/home/sri/example.pl'};
  $example-&gt;to(message =&gt; 'It works great!');
  my $app = $example-&gt;pattern-&gt;defaults-&gt;{app};
  $app-&gt;config(foo =&gt; 'bar');
  $app-&gt;log(app-&gt;log);
  # Mount application with host
  plugin Mount =&gt; {'example.com' =&gt; '/home/sri/myapp.pl'};
  # Host and path
  plugin Mount =&gt; {'example.com/myapp' =&gt; '/home/sri/myapp.pl'};
  # Or even hosts with wildcard subdomains
  plugin Mount =&gt; {'*.example.com/myapp' =&gt; '/home/sri/myapp.pl'};</code></pre><h2>DESCRIPTION</h2>
<p>Mojolicious::Plugin::Mount is a plugin that allows you to mount whole Mojolicious applications.</p>
<p>The code of this plugin is a good example for learning to build new plugins, you're welcome to fork it.</p>
<p>See &quot;PLUGINS&quot; in Mojolicious::Plugins for a list of plugins that are available by default.</p> <h2>METHODS</h2>
<p>Mojolicious::Plugin::Mount inherits all methods from Mojolicious::Plugin and implements the following new ones.</p> <h3>register</h3>
<pre>  my $route = $plugin-&gt;register(Mojolicious-&gt;new, {'/foo' =&gt; '/some/app.pl'});
</pre>
<p>Mount Mojolicious application and return the generated route, which is usually a Mojolicious::Routes::Route object.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
