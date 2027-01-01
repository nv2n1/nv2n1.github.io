---
title: "Mojolicious::Plugin(3)"
name: "mojolicious-plugin"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-plugin/"
description: "Mojolicious::Plugin – Plugin base class"
---

<p>Mojolicious::Plugin – Plugin base class</p> <h2>SYNOPSIS</h2>
<pre><code>  # CamelCase plugin name
  package Mojolicious::Plugin::MyPlugin;
  use Mojo::Base 'Mojolicious::Plugin', -signatures;
  sub register ($self, $app, $conf) {
    # Magic here! :)
  }</code></pre><h2>DESCRIPTION</h2>
<p>Mojolicious::Plugin is an abstract base class for Mojolicious plugins.</p>
<p>See &quot;PLUGINS&quot; in Mojolicious::Plugins for a list of plugins that are available by default.</p> <h2>METHODS</h2>
<p>Mojolicious::Plugin inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>register</h3>
<pre>  $plugin-&gt;register(Mojolicious-&gt;new);
  $plugin-&gt;register(Mojolicious-&gt;new, {foo =&gt; 'bar'});
</pre>
<p>This method will be called by Mojolicious::Plugins at startup time. Meant to be overloaded in a subclass.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
