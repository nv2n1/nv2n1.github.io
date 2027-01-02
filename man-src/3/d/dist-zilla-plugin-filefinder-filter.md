---
title: "Dist::Zilla::Plugin::FileFinder::Filter(3)"
name: "dist-zilla-plugin-filefinder-filter"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-filefinder-filter/"
description: "Dist::Zilla::Plugin::FileFinder::Filter – filter matches from other FileFinders"
---

<p>Dist::Zilla::Plugin::FileFinder::Filter – filter matches from other FileFinders</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>SYNOPSIS</h2>
<p>In your dist.ini:</p><pre><code>  [FileFinder::Filter / MyFiles]
  finder = :InstallModules ; find files from :InstallModules
  finder = :ExecFiles      ; or :ExecFiles
  skip  = ignore           ; that don't have "ignore" in the path</code></pre><h2>DESCRIPTION</h2>
<p>FileFinder::Filter is a FileFinder that selects files by filtering the selections of other FileFinders.</p>
<p>You specify one or more FileFinders to generate the initial list of files. Any file whose pathname matches any of the &quot;skip&quot; regexs is removed from that list.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>finder</h3>
<p>A FileFinder to supply the initial list of files. May occur multiple times.</p> <h3>skip</h3>
<p>The pathname must <i>not</i> match any of these regular expressions. May occur multiple times.</p> <h2>CREDITS</h2>
<p>This plugin was originally contributed by Christopher J. Madsen.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
