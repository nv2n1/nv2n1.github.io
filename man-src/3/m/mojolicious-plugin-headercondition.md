---
title: "Mojolicious::Plugin::HeaderCondition(3)"
name: "mojolicious-plugin-headercondition"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-plugin-headercondition/"
description: "Mojolicious::Plugin::HeaderCondition – Header condition plugin"
---

<p>Mojolicious::Plugin::HeaderCondition – Header condition plugin</p> <h2>SYNOPSIS</h2>
<pre><code>  # Mojolicious
  $app-&gt;plugin('HeaderCondition');
  $app-&gt;routes-&gt;get('/foo')-&gt;requires(headers =&gt; {Referer =&gt; qr/example\.com/});
  # Mojolicious::Lite
  plugin 'HeaderCondition';
  get '/' =&gt; (headers =&gt; {Referer =&gt; qr/example\.com/}) =&gt; sub {...};
  # All headers need to match
  $app-&gt;routes-&gt;get('/foo')-&gt;requires(headers =&gt; {
    'X-Secret-Header' =&gt; 'Foo',
    Referer =&gt; qr/example\.com/
  });
  # The "agent" condition is a shortcut for the "User-Agent" header
  get '/' =&gt; (agent =&gt; qr/Firefox/) =&gt; sub {...};
  # The "host" condition is a shortcut for the detected host
  get '/' =&gt; (host =&gt; qr/mojolicious\.org/) =&gt; sub {...};</code></pre><h2>DESCRIPTION</h2>
<p>Mojolicious::Plugin::HeaderCondition is a route condition for header-based routes.</p>
<p>This is a core plugin, that means it is always enabled and its code a good example for learning to build new plugins, you're welcome to fork it.</p>
<p>See &quot;PLUGINS&quot; in Mojolicious::Plugins for a list of plugins that are available by default.</p> <h2>METHODS</h2>
<p>Mojolicious::Plugin::HeaderCondition inherits all methods from Mojolicious::Plugin and implements the following new ones.</p> <h3>register</h3>
<pre>  $plugin-&gt;register(Mojolicious-&gt;new);
</pre>
<p>Register conditions in Mojolicious application.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
