---
title: "Dist::Zilla::Plugin::PruneCruft(3)"
name: "dist-zilla-plugin-prunecruft"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-prunecruft/"
description: "Dist::Zilla::Plugin::PruneCruft – prune stuff that you probably don't mean to include"
---

<p>Dist::Zilla::Plugin::PruneCruft – prune stuff that you probably don't mean to include</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>SYNOPSIS</h2>
<p>This plugin tries to compensate for the stupid crap that turns up in your working copy, removing it before it gets into your dist and screws everything up.</p><p>In your dist.ini:</p><pre><code>  [PruneCruft]</code></pre><p>If you would like to exclude certain exclusions, use the "except" option (it can be specified multiple times):</p><pre><code>  [PruneCruft]
  except = \.gitignore
  except = t/.*/\.keep$</code></pre><p>This plugin is included in the @Basic bundle.</p><h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>SEE ALSO</h2>
<p>Dist::Zilla plugins: @Basic, PruneFiles, ManifestSkip.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
