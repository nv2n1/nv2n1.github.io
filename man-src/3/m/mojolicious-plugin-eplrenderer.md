---
title: "Mojolicious::Plugin::EPLRenderer(3)"
name: "mojolicious-plugin-eplrenderer"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-plugin-eplrenderer/"
description: "Mojolicious::Plugin::EPLRenderer – Embedded Perl Lite renderer plugin"
---

<p>Mojolicious::Plugin::EPLRenderer – Embedded Perl Lite renderer plugin</p> <h2>SYNOPSIS</h2>
<pre><code>  # Mojolicious
  $app-&gt;plugin('EPLRenderer');
  # Mojolicious::Lite
  plugin 'EPLRenderer';</code></pre><h2>DESCRIPTION</h2>
<p>Mojolicious::Plugin::EPLRenderer is a renderer for &quot;epl&quot; templates, which are pretty much just raw Mojo::Template.</p>
<p>This is a core plugin, that means it is always enabled and its code a good example for learning to build new plugins, you're welcome to fork it.</p>
<p>See &quot;PLUGINS&quot; in Mojolicious::Plugins for a list of plugins that are available by default.</p> <h2>METHODS</h2>
<p>Mojolicious::Plugin::EPLRenderer inherits all methods from Mojolicious::Plugin and implements the following new ones.</p> <h3>register</h3>
<pre>  $plugin-&gt;register(Mojolicious-&gt;new);
</pre>
<p>Register renderer in Mojolicious application.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
