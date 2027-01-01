---
title: "Mojolicious::Plugins(3)"
name: "mojolicious-plugins"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-plugins/"
description: "Mojolicious::Plugins – Plugin manager"
---

<p>Mojolicious::Plugins – Plugin manager</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojolicious::Plugins;
  my $plugins = Mojolicious::Plugins-&gt;new;
  push @{$plugins-&gt;namespaces}, 'MyApp::Plugin';</code></pre><h2>DESCRIPTION</h2>
<p>Mojolicious::Plugins is the plugin manager of Mojolicious.</p> <h2>PLUGINS</h2>
<p>The following plugins are included in the Mojolicious distribution as examples.</p>
<dl> 
<dt>Mojolicious::Plugin::Config</dt> 
<dd>Perl-ish configuration files.</dd> 
<dt>Mojolicious::Plugin::DefaultHelpers</dt> 
<dd>General purpose helper collection, loaded automatically.</dd> 
<dt>Mojolicious::Plugin::EPLRenderer</dt> 
<dd>Renderer for plain embedded Perl templates, loaded automatically.</dd> 
<dt>Mojolicious::Plugin::EPRenderer</dt> 
<dd>Renderer for more sophisticated embedded Perl templates, loaded automatically.</dd> 
<dt>Mojolicious::Plugin::HeaderCondition</dt> 
<dd>Route condition for all kinds of headers, loaded automatically.</dd> 
<dt>Mojolicious::Plugin::JSONConfig</dt> 
<dd>JSON configuration files.</dd> 
<dt>Mojolicious::Plugin::Mount</dt> 
<dd>Mount whole Mojolicious applications.</dd> 
<dt>Mojolicious::Plugin::NotYAMLConfig</dt> 
<dd>YAML configuration files.</dd> 
<dt>Mojolicious::Plugin::TagHelpers</dt> 
<dd>Template specific helper collection, loaded automatically.</dd>
</dl> <h2>EVENTS</h2>
<p>Mojolicious::Plugins inherits all events from Mojo::EventEmitter.</p> <h2>ATTRIBUTES</h2>
<p>Mojolicious::Plugins implements the following attributes.</p> <h3>namespaces</h3>
<pre>  my $namespaces = $plugins-&gt;namespaces;
  $plugins       = $plugins-&gt;namespaces(['Mojolicious::Plugin']);
</pre>
<p>Namespaces to load plugins from, defaults to Mojolicious::Plugin.</p>

<pre>  # Add another namespace to load plugins from
  push @{$plugins-&gt;namespaces}, 'MyApp::Plugin';
</pre> <h2>METHODS</h2>
<p>Mojolicious::Plugins inherits all methods from Mojo::EventEmitter and implements the following new ones.</p> <h3>emit_chain</h3>
<pre>  $plugins-&gt;emit_chain('foo');
  $plugins-&gt;emit_chain(foo =&gt; 123);
</pre>
<p>Emit events as chained hooks.</p> <h3>emit_hook</h3>
<pre>  $plugins = $plugins-&gt;emit_hook('foo');
  $plugins = $plugins-&gt;emit_hook(foo =&gt; 123);
</pre>
<p>Emit events as hooks.</p> <h3>emit_hook_reverse</h3>
<pre>  $plugins = $plugins-&gt;emit_hook_reverse('foo');
  $plugins = $plugins-&gt;emit_hook_reverse(foo =&gt; 123);
</pre>
<p>Emit events as hooks in reverse order.</p> <h3>load_plugin</h3>
<pre>  my $plugin = $plugins-&gt;load_plugin('some_thing');
  my $plugin = $plugins-&gt;load_plugin('SomeThing');
  my $plugin = $plugins-&gt;load_plugin('MyApp::Plugin::SomeThing');
</pre>
<p>Load a plugin from the configured namespaces or by full module name.</p> <h3>register_plugin</h3>
<pre>  $plugins-&gt;register_plugin('some_thing', Mojolicious-&gt;new);
  $plugins-&gt;register_plugin('some_thing', Mojolicious-&gt;new, foo =&gt; 23);
  $plugins-&gt;register_plugin('some_thing', Mojolicious-&gt;new, {foo =&gt; 23});
  $plugins-&gt;register_plugin('SomeThing', Mojolicious-&gt;new);
  $plugins-&gt;register_plugin('SomeThing', Mojolicious-&gt;new, foo =&gt; 23);
  $plugins-&gt;register_plugin('SomeThing', Mojolicious-&gt;new, {foo =&gt; 23});
  $plugins-&gt;register_plugin('MyApp::Plugin::SomeThing', Mojolicious-&gt;new);
  $plugins-&gt;register_plugin(
    'MyApp::Plugin::SomeThing', Mojolicious-&gt;new, foo =&gt; 23);
  $plugins-&gt;register_plugin(
    'MyApp::Plugin::SomeThing', Mojolicious-&gt;new, {foo =&gt; 23});
</pre>
<p>Load a plugin from the configured namespaces or by full module name and run &quot;register&quot;, optional arguments are passed through.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
