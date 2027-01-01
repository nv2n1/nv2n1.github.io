---
title: "Mojolicious::Plugin::Config(3)"
name: "mojolicious-plugin-config"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-plugin-config/"
description: "Mojolicious::Plugin::Config – Perl-ish configuration plugin"
---

<p>Mojolicious::Plugin::Config – Perl-ish configuration plugin</p> <h2>SYNOPSIS</h2>
<pre><code>  # myapp.conf (it's just Perl returning a hash)
  {
    # Just a value
    foo =&gt; "bar",
    # Nested data structures are fine too
    baz =&gt; ['♥'],
    # You have full access to the application
    music_dir =&gt; app-&gt;home-&gt;child('music')
  };
  # Mojolicious
  my $config = $app-&gt;plugin('Config');
  say $config-&gt;{foo};
  # Mojolicious::Lite
  my $config = plugin 'Config';
  say $config-&gt;{foo};
  # foo.html.ep
  %= config-&gt;{foo}
  # The configuration is available application-wide
  my $config = app-&gt;config;
  say $config-&gt;{foo};
  # Everything can be customized with options
  my $config = plugin Config =&gt; {file =&gt; '/etc/myapp.stuff'};</code></pre><h2>DESCRIPTION</h2>
<p>Mojolicious::Plugin::Config is a Perl-ish configuration plugin.</p>
<p>The application object can be accessed via $app or the &quot;app&quot; function, strict, warnings, utf8 and Perl 5.16 features are automatically enabled. A default configuration filename in the application home directory will be generated from the value of &quot;moniker&quot; in Mojolicious (&quot;$moniker.conf&quot;). You can extend the normal configuration file &quot;$moniker.conf&quot; with &quot;mode&quot; specific ones like &quot;$moniker.$mode.conf&quot;, which will be detected automatically.</p>
<p>These configuration values are currently reserved:</p>
<dl> 
<dt>&quot;config_override&quot;</dt> 
<dd>If this configuration value has been set in &quot;config&quot; in Mojolicious when this plugin is loaded, it will not do anything besides loading deployment specific plugins.</dd> 
<dt>&quot;plugins&quot;</dt> 
<dd> <pre>  plugins =&gt; [{SetUserGroup =&gt; {user =&gt; 'sri', group =&gt; 'staff'}}]
    </pre> <p>One or more deployment specific plugins that should be loaded right after this plugin has been loaded.</p> </dd>
</dl>
<p>The code of this plugin is a good example for learning to build new plugins, you're welcome to fork it.</p>
<p>See &quot;PLUGINS&quot; in Mojolicious::Plugins for a list of plugins that are available by default.</p> <h2>OPTIONS</h2>
<p>Mojolicious::Plugin::Config supports the following options.</p> <h3>default</h3>
<pre>  # Mojolicious::Lite
  plugin Config =&gt; {default =&gt; {foo =&gt; 'bar'}};
</pre>
<p>Default configuration, making configuration files optional.</p> <h3>ext</h3>
<pre>  # Mojolicious::Lite
  plugin Config =&gt; {ext =&gt; 'stuff'};
</pre>
<p>File extension for generated configuration filenames, defaults to &quot;conf&quot;.</p> <h3>file</h3>
<pre>  # Mojolicious::Lite
  plugin Config =&gt; {file =&gt; 'myapp.conf'};
  plugin Config =&gt; {file =&gt; '/etc/foo.stuff'};
</pre>
<p>Path to configuration file, absolute or relative to the application home directory, defaults to the value of the &quot;MOJO_CONFIG&quot; environment variable or &quot;$moniker.conf&quot; in the application home directory.</p> <h2>METHODS</h2>
<p>Mojolicious::Plugin::Config inherits all methods from Mojolicious::Plugin and implements the following new ones.</p> <h3>load</h3>
<pre>  $plugin-&gt;load($file, $conf, $app);
</pre>
<p>Loads configuration file and passes the content to &quot;parse&quot;.</p>

<pre>  sub load ($self, $file, $conf, $app) {
    ...
    return $self-&gt;parse($content, $file, $conf, $app);
  }
</pre> <h3>parse</h3>
<pre>  $plugin-&gt;parse($content, $file, $conf, $app);
</pre>
<p>Parse configuration file.</p>

<pre>  sub parse ($self, $content, $file, $conf, $app) {
    ...
    return $hash;
  }
</pre> <h3>register</h3>
<pre>  my $config = $plugin-&gt;register(Mojolicious-&gt;new);
  my $config = $plugin-&gt;register(Mojolicious-&gt;new, {file =&gt; '/etc/app.conf'});
</pre>
<p>Register plugin in Mojolicious application and merge configuration.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
