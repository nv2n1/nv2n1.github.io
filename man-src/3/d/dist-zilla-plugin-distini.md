---
title: "Dist::Zilla::Plugin::DistINI(3)"
name: "dist-zilla-plugin-distini"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-distini/"
description: "Dist::Zilla::Plugin::DistINI – a plugin to add a dist.ini to newly-minted dists"
---

<p>Dist::Zilla::Plugin::DistINI – a plugin to add a dist.ini to newly-minted dists</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>DESCRIPTION</h2>
<p>This plugins produces a <i>dist.ini</i> file in a new dist, specifying the required core attributes from the dist being minted.</p>
<p>This plugin is dead simple and pretty stupid, but should get better as dist minting facilities improve. For example, it will not specify any plugins.</p>
<p>In the meantime, you may be happier with a <i>dist.ini</i> template.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>append_file</h3>
<p>This parameter may be a filename in the profile's directory to append to the generated <i>dist.ini</i> with things like plugins. In other words, if your make this file, called <i>plugins.ini</i>:</p>

<pre>  [@Basic]
  [NextRelease]
  [@Git]
</pre>
<p>...and your <i>profile.ini</i> includes:</p>

<pre>  [DistINI]
  append_file = plugins.ini
</pre>
<p>...then the generated &quot;dist.ini&quot; in a newly-minted dist will look something like this:</p>

<pre>  name    = My-New-Dist
  author  = E. Xavier Ample &lt;example@example.com&gt;
  license = Perl_5
  copyright_holder = E. Xavier Ample
  copyright_year   = 2010
  [@Basic]
  [NextRelease]
  [@Git]
</pre> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
