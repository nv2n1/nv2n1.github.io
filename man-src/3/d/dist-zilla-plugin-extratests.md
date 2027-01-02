---
title: "Dist::Zilla::Plugin::ExtraTests(3)"
name: "dist-zilla-plugin-extratests"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-extratests/"
description: "Dist::Zilla::Plugin::ExtraTests – rewrite ./xt tests to ./t tests with skips"
---

<p>Dist::Zilla::Plugin::ExtraTests – rewrite ./xt tests to ./t tests with skips</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>DESCRIPTION</h2>
<p>This plugin rewrites tests found in the following directories:</p>

<pre>  ./xt/author  - tests for author testing (env AUTHOR_TESTING is true)
  ./xt/release - tests for pre-release testers (env RELEASE_TESTING is true)
  ./xt/smoke   - tests for automated testers (env AUTOMATED_TESTING is true)
</pre>
<p>The tests are renamed and moved to <i>./t</i>, and they are rewritten to include some simple Perl code to skip all included tests if the correct env vars are not set.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
