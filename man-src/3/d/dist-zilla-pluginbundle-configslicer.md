---
title: "Dist::Zilla::PluginBundle::ConfigSlicer(3)"
name: "dist-zilla-pluginbundle-configslicer"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-pluginbundle-configslicer/"
description: "Dist::Zilla::PluginBundle::ConfigSlicer – Load another bundle and override its plugin configurations"
---

<p>Dist::Zilla::PluginBundle::ConfigSlicer – Load another bundle and override its plugin configurations</p> <h2>VERSION</h2>
<p>version 0.202</p> <h2>SYNOPSIS</h2>
<pre><code>  ; in your dist.ini:
  [@ConfigSlicer]
  -bundle = @Classic
  -remove = PodVersion
  -remove = Manifest
  option = for_classic
  ManifestSkip.skipfile = something.weird</code></pre><h2>DESCRIPTION</h2>
<p>This plugin bundle actually wraps and modifies another plugin bundle. It extends @Filter and additionally consumes Dist::Zilla::Role::PluginBundle::Config::Slicer so that any plugin options will be passed in.</p>
<p>This way you can override the plugin configuration for any bundle that doesn't consume Dist::Zilla::Role::PluginBundle::Config::Slicer as if it did!</p> <h2>SEE ALSO</h2>
<ul> <li>Dist::Zilla::PluginBundle::Filter</li> <li>Dist::Zilla::Role::PluginBundle::Config::Slicer</li>
</ul> <h2>AUTHOR</h2>
<p>Randy Stauner &lt;rwstauner@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Randy Stauner.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
