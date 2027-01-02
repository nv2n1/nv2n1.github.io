---
title: "Dist::Zilla::App::Command::test(3)"
name: "dist-zilla-app-command-test"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-app-command-test/"
description: "Dist::Zilla::App::Command::test – test your dist"
---

<p>Dist::Zilla::App::Command::test – test your dist</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>SYNOPSIS</h2>
<pre><code>  dzil test [ --release ] [ --no-author ] [ --automated ] [ --extended ] [ --all ]</code></pre><h2>DESCRIPTION</h2>
<p>This command is a thin wrapper around the test method in Dist::Zilla. It builds your dist and runs the tests with the AUTHOR_TESTING environment variable turned on, so it's like doing this:</p>

<pre>  export AUTHOR_TESTING=1
  dzil build --no-tgz
  cd $BUILD_DIRECTORY
  perl Makefile.PL
  make
  make test
</pre>
<p>A build that fails tests will be left behind for analysis, and <i>dzil</i> will exit a non-zero value. If the tests are successful, the build directory will be removed and <i>dzil</i> will exit with status 0.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>OPTIONS</h2> <h3>--release</h3>
<p>This will run the test suite with RELEASE_TESTING=1</p> <h3>--automated</h3>
<p>This will run the test suite with AUTOMATED_TESTING=1</p> <h3>--extended</h3>
<p>This will run the test suite with EXTENDED_TESTING=1</p> <h3>--no-author</h3>
<p>This will run the test suite without setting AUTHOR_TESTING</p> <h3>--all</h3>
<p>Equivalent to --release --automated --extended --author</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
