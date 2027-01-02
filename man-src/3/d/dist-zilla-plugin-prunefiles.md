---
title: "Dist::Zilla::Plugin::PruneFiles(3)"
name: "dist-zilla-plugin-prunefiles"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-prunefiles/"
description: "Dist::Zilla::Plugin::PruneFiles – prune arbitrary files from the dist"
---

<p>Dist::Zilla::Plugin::PruneFiles – prune arbitrary files from the dist</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>SYNOPSIS</h2>
<p>This plugin allows you to explicitly prune some files from your distribution. You can either specify the exact set of files (with the "filenames" parameter) or provide the regular expressions to check (using "match").</p><p>This is useful if another plugin (maybe a FileGatherer) adds a bunch of files, and you only want a subset of them.</p><p>In your dist.ini:</p><pre><code>  [PruneFiles]
  filename = xt/release/pod-coverage.t ; pod coverage tests are for jerks
  filename = todo-list.txt             ; keep our secret plans to ourselves
  match     = ^test_data/
  match     = ^test.cvs$</code></pre><h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>filenames</h3>
<p>This is an arrayref of filenames to be pruned from the distribution.</p> <h3>matches</h3>
<p>This is an arrayref of regular expressions and files matching any of them, will be pruned from the distribution.</p> <h2>SEE ALSO</h2>
<p>Dist::Zilla plugins: PruneCruft, GatherDir, ManifestSkip.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
