---
title: "Dist::Zilla::Plugin::TestRelease(3)"
name: "dist-zilla-plugin-testrelease"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-testrelease/"
description: "Dist::Zilla::Plugin::TestRelease – extract archive and run tests before releasing the dist"
---

<p>Dist::Zilla::Plugin::TestRelease – extract archive and run tests before releasing the dist</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>DESCRIPTION</h2>
<p>This plugin runs before a release happens. It will extract the to-be-released archive into a temporary directory and use the TestRunner plugins to run its tests. If the tests fail, the release is aborted and the temporary directory is left in place. If the tests pass, the temporary directory is cleaned up and the release process continues.</p>
<p>This will set the RELEASE_TESTING and AUTHOR_TESTING env vars while running the test suite.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>CREDITS</h2>
<p>This plugin was originally contributed by Christopher J. Madsen.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
