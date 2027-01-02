---
title: "Dist::Zilla::Role::PluginBundle::Config::Slicer(3)"
name: "dist-zilla-role-pluginbundle-config-slicer"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-role-pluginbundle-config-slicer/"
description: "Dist::Zilla::Role::PluginBundle::Config::Slicer – Pass Portions of Bundle Config to Plugins"
---

<p>Dist::Zilla::Role::PluginBundle::Config::Slicer – Pass Portions of Bundle Config to Plugins</p> <h2>VERSION</h2>
<p>version 0.202</p> <h2>SYNOPSIS</h2>
<pre><code>  # in Dist::Zilla::PluginBundle::MyBundle
  with (
    'Dist::Zilla::Role::PluginBundle', # or PluginBundle::Easy
    'Dist::Zilla::Role::PluginBundle::Config::Slicer'
  );
  # Config::Slicer should probably be last
  # (unless you're doing something more complex)</code></pre><h2>DESCRIPTION</h2>
<p>This role enables your Dist::Zilla Plugin Bundle to accept configuration customizations for the plugins it will load and merge them transparently.</p>

<pre>  # dist.ini
  [@MyBundle]
  option = 1
  Included::Plugin.attribute = overwrite value
  AnotherPlug.array[0] = append value
  AnotherPlug.array[1] = append another value
</pre>
<p>See &quot;CONFIGURATION SYNTAX&quot; in Config::MVP::Slicer for details on how the configurations are handled.</p>
<p>This role adds a method modifier to &quot;bundle_config&quot;, which is the method that the root &quot;PluginBundle&quot; role requires, and that &quot;PluginBundle::Easy&quot; wraps.</p>
<p>After &quot;bundle_config&quot; is called the modifier will update the returned plugin configurations with any values that were customized in the main bundle config.</p>
<p>Most of the work is done by Dist::Zilla::Config::Slicer (a subclass of Config::MVP::Slicer). Check out those modules if you want the same functionality but don't want to consume this role in your bundle.</p> <h2>SEE ALSO</h2>
<ul> <li>Config::MVP::Slicer</li> <li>Dist::Zilla</li> <li>Dist::Zilla::Config::Slicer</li> <li>Dist::Zilla::Role::PluginBundle</li> <li>Dist::Zilla::Role::PluginBundle::Easy</li> <li>Dist::Zilla::PluginBundle::ConfigSlicer</li>
</ul> <h2>AUTHOR</h2>
<p>Randy Stauner &lt;rwstauner@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Randy Stauner.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
