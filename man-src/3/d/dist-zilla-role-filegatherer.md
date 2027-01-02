---
title: "Dist::Zilla::Role::FileGatherer(3)"
name: "dist-zilla-role-filegatherer"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-role-filegatherer/"
description: "Dist::Zilla::Role::FileGatherer – something that gathers files into the distribution"
---

<p>Dist::Zilla::Role::FileGatherer – something that gathers files into the distribution</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>DESCRIPTION</h2>
<p>A FileGatherer plugin is a special sort of FileInjector that runs early in the build cycle, finding files to include in the distribution. It is expected to call its &quot;add_file&quot; method to add one or more files to inclusion.</p>
<p>Plugins implementing FileGatherer must provide a &quot;gather_files&quot; method, which will be called during the build process.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
