---
title: "Mojolicious::Plugin::EPRenderer(3)"
name: "mojolicious-plugin-eprenderer"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-plugin-eprenderer/"
description: "Mojolicious::Plugin::EPRenderer – Embedded Perl renderer plugin"
---

<p>Mojolicious::Plugin::EPRenderer – Embedded Perl renderer plugin</p> <h2>SYNOPSIS</h2>
<pre><code>  # Mojolicious
  $app-&gt;plugin('EPRenderer');
  $app-&gt;plugin(EPRenderer =&gt; {name =&gt; 'foo'});
  $app-&gt;plugin(EPRenderer =&gt; {name =&gt; 'bar', template =&gt; {line_start =&gt; '.'}});
  # Mojolicious::Lite
  plugin 'EPRenderer';
  plugin EPRenderer =&gt; {name =&gt; 'foo'};
  plugin EPRenderer =&gt; {name =&gt; 'bar', template =&gt; {line_start =&gt; '.'}};</code></pre><h2>DESCRIPTION</h2>
<p>Mojolicious::Plugin::EPRenderer is a renderer for Embedded Perl templates. For more information see &quot;Embedded Perl&quot; in Mojolicious::Guides::Rendering.</p>
<p>This is a core plugin, that means it is always enabled and its code a good example for learning to build new plugins, you're welcome to fork it.</p>
<p>See &quot;PLUGINS&quot; in Mojolicious::Plugins for a list of plugins that are available by default.</p> <h2>OPTIONS</h2>
<p>Mojolicious::Plugin::EPRenderer supports the following options.</p> <h3>name</h3>
<pre>  # Mojolicious::Lite
  plugin EPRenderer =&gt; {name =&gt; 'foo'};
</pre>
<p>Handler name, defaults to &quot;ep&quot;.</p> <h3>template</h3>
<pre>  # Mojolicious::Lite
  plugin EPRenderer =&gt; {template =&gt; {line_start =&gt; '.'}};
</pre>
<p>Attribute values passed to Mojo::Template objects used to render templates.</p> <h2>METHODS</h2>
<p>Mojolicious::Plugin::EPRenderer inherits all methods from Mojolicious::Plugin::EPLRenderer and implements the following new ones.</p> <h3>register</h3>
<pre>  $plugin-&gt;register(Mojolicious-&gt;new);
  $plugin-&gt;register(Mojolicious-&gt;new, {name =&gt; 'foo'});
</pre>
<p>Register renderer in Mojolicious application.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
