---
title: "Dist::Zilla::Role::PrereqScanner(3)"
name: "dist-zilla-role-prereqscanner"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-role-prereqscanner/"
description: "Dist::Zilla::Role::PrereqScanner – automatically extract prereqs from your modules"
---

<p>Dist::Zilla::Role::PrereqScanner – automatically extract prereqs from your modules</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>finder</h3>
<p>This is the name of a FileFinder whose files will be scanned to determine runtime prerequisites. It may be specified multiple times. The default value is &quot;:InstallModules&quot; and &quot;:ExecFiles&quot;.</p> <h3>test_finder</h3>
<p>Just like &quot;finder&quot;, but for test-phase prerequisites. The default value is &quot;:TestFiles&quot;.</p> <h3>configure_finder</h3>
<p>Just like &quot;finder&quot;, but for configure-phase prerequisites. There is no default value; AutoPrereqs will not determine configure-phase prerequisites unless you set configure_finder.</p> <h3>develop_finder</h3>
<p>Just like &lt;finder&gt;, but for develop-phase prerequisites. The default value is &quot;:ExtraTestFiles&quot;.</p> <h3>skips</h3>
<p>This is an arrayref of regular expressions, derived from all the 'skip' lines in the configuration. Any module names matching any of these regexes will not be registered as prerequisites.</p> <h2>SEE ALSO</h2>
<p>Dist::Zilla::Plugin::AutoPrereqs.</p> <h2>CREDITS</h2>
<p>The role was provided by Olivier Mengué (DOLMEN) and Philippe Bruhat (BOOK) at Perl QA Hackathon 2016 (but it is just a refactor of the AutoPrereqs plugin).</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
