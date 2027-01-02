---
title: "Dist::Zilla::App::Command::clean(3)"
name: "dist-zilla-app-command-clean"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-app-command-clean/"
description: "Dist::Zilla::App::Command::clean – clean up after build, test, or install"
---

<p>Dist::Zilla::App::Command::clean – clean up after build, test, or install</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>SYNOPSIS</h2>
<pre><code>  dzil clean [ --dry-run|-n ]</code></pre><p>This command removes some files that are created during build, test, and install. It's a very thin layer over the "clean" method on the Dist::Zilla object. The documentation for that method gives more information about the files that will be removed.</p><h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>OPTIONS</h2> <h3>-n, --dry-run</h3>
<p>Nothing is removed; instead, everything that would be removed will be listed.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
