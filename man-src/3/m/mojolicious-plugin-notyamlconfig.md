---
title: "Mojolicious::Plugin::NotYAMLConfig(3)"
name: "mojolicious-plugin-notyamlconfig"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-plugin-notyamlconfig/"
description: "Mojolicious::Plugin::NotYAMLConfig – Not quite YAML configuration plugin"
---

<p>Mojolicious::Plugin::NotYAMLConfig – Not quite YAML configuration plugin</p> <h2>SYNOPSIS</h2>
<pre><code>  # myapp.yml (it's just YAML with embedded Perl)
  ---
  foo: bar
  baz:
    - ♥
  music_dir: &lt;%= app-&gt;home-&gt;child('music') %&gt;
  # Mojolicious
  my $config = $app-&gt;plugin('NotYAMLConfig');
  say $config-&gt;{foo};
  # Mojolicious::Lite
  my $config = plugin 'NotYAMLConfig';
  say $config-&gt;{foo};
  # foo.html.ep
  %= config-&gt;{foo}
  # The configuration is available application-wide
  my $config = app-&gt;config;
  say $config-&gt;{foo};
  # Everything can be customized with options
  my $config = plugin NotYAMLConfig =&gt; {file =&gt; '/etc/myapp.conf'};</code></pre><h2>DESCRIPTION</h2>
<p>Mojolicious::Plugin::NotYAMLConfig is a YAML configuration plugin that preprocesses its input with Mojo::Template. By default it uses CPAN::Meta::YAML for parsing, which is not the best YAML module available, but good enough for most config files. If you need something more correct you can use a different module like YAML::XS with the &quot;module&quot; option.</p>
<p>The application object can be accessed via $app or the &quot;app&quot; function. A default configuration filename in the application home directory will be generated from the value of &quot;moniker&quot; in Mojolicious (&quot;$moniker.yml&quot;). You can extend the normal configuration file &quot;$moniker.yml&quot; with &quot;mode&quot; specific ones like &quot;$moniker.$mode.yml&quot;, which will be detected automatically.</p>
<p>These configuration values are currently reserved:</p>
<dl> 
<dt>&quot;config_override&quot;</dt> 
<dd>If this configuration value has been set in &quot;config&quot; in Mojolicious when this plugin is loaded, it will not do anything besides loading deployment specific plugins.</dd> 
<dt>&quot;plugins&quot;</dt> 
<dd> <pre>  plugins:
    - SetUserGroup:
        user: sri
        group: staff
    </pre> <p>One or more deployment specific plugins that should be loaded right after this plugin has been loaded.</p> </dd>
</dl>
<p>The code of this plugin is a good example for learning to build new plugins, you're welcome to fork it.</p>
<p>See &quot;PLUGINS&quot; in Mojolicious::Plugins for a list of plugins that are available by default.</p> <h2>OPTIONS</h2>
<p>Mojolicious::Plugin::NotYAMLConfig inherits all options from Mojolicious::Plugin::JSONConfig and supports the following new ones.</p> <h3>module</h3>
<pre>  # Mojolicious::Lite
  plugin NotYAMLConfig =&gt; {module =&gt; 'YAML::PP'};
</pre>
<p>Alternative YAML module to use for parsing.</p> <h2>METHODS</h2>
<p>Mojolicious::Plugin::NotYAMLConfig inherits all methods from Mojolicious::Plugin::JSONConfig and implements the following new ones.</p> <h3>parse</h3>
<pre>  $plugin-&gt;parse($content, $file, $conf, $app);
</pre>
<p>Process content with &quot;render&quot; in Mojolicious::Plugin::JSONConfig and parse it with CPAN::Meta::YAML.</p>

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
<p>Register plugin in Mojolicious application and merge configuration.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
