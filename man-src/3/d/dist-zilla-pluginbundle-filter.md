---
title: "Dist::Zilla::PluginBundle::Filter(3)"
name: "dist-zilla-pluginbundle-filter"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-pluginbundle-filter/"
description: "Dist::Zilla::PluginBundle::Filter – use another bundle, with some plugins removed"
---

<p>Dist::Zilla::PluginBundle::Filter – use another bundle, with some plugins removed</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>SYNOPSIS</h2>
<p>In your dist.ini:</p><pre><code>  [@Filter]
  -bundle = @Basic
  -version = 5.031
  -remove = ShareDir
  -remove = UploadToCPAN
  option = for_basic</code></pre><h2>DESCRIPTION</h2>
<p>This plugin bundle actually wraps and modifies another plugin bundle. It includes all the configuration for the bundle named in the &quot;-bundle&quot; attribute, but removes all the entries whose package is given in the &quot;-remove&quot; attributes.</p>
<p>A minimum required version of the bundle can be specified with the &quot;-version&quot; attribute.</p>
<p>Options not prefixed with &quot;-&quot; will be passed to the bundle to be filtered.</p>
<p><b>NOTE:</b> When you filter a bundle you <b>SHOULD NOT</b> include it directly in your &quot;dist.ini&quot; file. This plugin will take care of including it for you.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>SEE ALSO</h2>
<p>Core Dist::Zilla plugins: @Basic.</p>
<p>Dist::Zilla roles: PluginBundle.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
