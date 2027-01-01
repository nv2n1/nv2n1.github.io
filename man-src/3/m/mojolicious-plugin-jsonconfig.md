---
title: "Mojolicious::Plugin::JSONConfig(3)"
name: "mojolicious-plugin-jsonconfig"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-plugin-jsonconfig/"
description: "Mojolicious::Plugin::JSONConfig – JSON configuration plugin"
---

<p>Mojolicious::Plugin::JSONConfig – JSON configuration plugin</p> <h2>SYNOPSIS</h2>
<pre><code>  # myapp.json (it's just JSON with embedded Perl)
  {
    %# Just a value
    "foo": "bar",
    %# Nested data structures are fine too
    "baz": ["♥"],
    %# You have full access to the application
    "music_dir": "&lt;%= app-&gt;home-&gt;child('music') %&gt;"
  }
  # Mojolicious
  my $config = $app-&gt;plugin('JSONConfig');
  say $config-&gt;{foo};
  # Mojolicious::Lite
  my $config = plugin 'JSONConfig';
  say $config-&gt;{foo};
  # foo.html.ep
  %= config-&gt;{foo}
  # The configuration is available application-wide
  my $config = app-&gt;config;
  say $config-&gt;{foo};
  # Everything can be customized with options
  my $config = plugin JSONConfig =&gt; {file =&gt; '/etc/myapp.conf'};</code></pre><h2>DESCRIPTION</h2>
<p>Mojolicious::Plugin::JSONConfig is a JSON configuration plugin that preprocesses its input with Mojo::Template.</p>
<p>The application object can be accessed via $app or the &quot;app&quot; function. A default configuration filename in the application home directory will be generated from the value of &quot;moniker&quot; in Mojolicious (&quot;$moniker.json&quot;). You can extend the normal configuration file &quot;$moniker.json&quot; with &quot;mode&quot; specific ones like &quot;$moniker.$mode.json&quot;, which will be detected automatically.</p>
<p>These configuration values are currently reserved:</p>
<dl> 
<dt>&quot;config_override&quot;</dt> 
<dd>If this configuration value has been set in &quot;config&quot; in Mojolicious when this plugin is loaded, it will not do anything besides loading deployment specific plugins.</dd> 
<dt>&quot;plugins&quot;</dt> 
<dd> <pre>  &quot;plugins&quot;: [{&quot;SetUserGroup&quot;: {&quot;user&quot;: &quot;sri&quot;, &quot;group&quot;: &quot;staff&quot;}}]
    </pre> <p>One or more deployment specific plugins that should be loaded right after this plugin has been loaded.</p> </dd>
</dl>
<p>The code of this plugin is a good example for learning to build new plugins, you're welcome to fork it.</p>
<p>See &quot;PLUGINS&quot; in Mojolicious::Plugins for a list of plugins that are available by default.</p> <h2>OPTIONS</h2>
<p>Mojolicious::Plugin::JSONConfig inherits all options from Mojolicious::Plugin::Config and supports the following new ones.</p> <h3>template</h3>
<pre>  # Mojolicious::Lite
  plugin JSONConfig =&gt; {template =&gt; {line_start =&gt; '.'}};
</pre>
<p>Attribute values passed to Mojo::Template object used to preprocess configuration files.</p> <h2>METHODS</h2>
<p>Mojolicious::Plugin::JSONConfig inherits all methods from Mojolicious::Plugin::Config and implements the following new ones.</p> <h3>parse</h3>
<pre>  $plugin-&gt;parse($content, $file, $conf, $app);
</pre>
<p>Process content with &quot;render&quot; and parse it with Mojo::JSON.</p>

<pre>  sub parse ($self, $content, $file, $conf, $app) {
    ...
    $content = $self-&gt;render($content, $file, $conf, $app);
    ...
    return $hash;
  }
</pre> <h3>register</h3>
<pre>  my $config = $plugin-&gt;register(Mojolicious-&gt;new);
  my $config = $plugin-&gt;register(Mojolicious-&gt;new, {file =&gt; '/etc/foo.conf'});
</pre>
<p>Register plugin in Mojolicious application and merge configuration.</p> <h3>render</h3>
<pre>  $plugin-&gt;render($content, $file, $conf, $app);
</pre>
<p>Process configuration file with Mojo::Template.</p>

<pre>  sub render ($self, $content, $file, $conf, $app) {
    ...
    return $content;
  }
</pre> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
