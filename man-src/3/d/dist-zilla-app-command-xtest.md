---
title: "Dist::Zilla::App::Command::xtest(3)"
name: "dist-zilla-app-command-xtest"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-app-command-xtest/"
description: "Dist::Zilla::App::Command::xtest – run xt tests for your dist"
---

<p>Dist::Zilla::App::Command::xtest – run xt tests for your dist</p> <h2>VERSION</h2>
<p>version 0.029</p> <h2>SYNOPSIS</h2>
<p>Run xt tests for your distribution:</p><pre><code>  dzil xtest [ --no-author] [ --no-release ] [ --no-automated ] [ --all ]</code></pre><p>This runs with AUTHOR_TESTING and RELEASE_TESTING environment variables turned on, so it's like doing this:</p><pre><code>  export AUTHOR_TESTING=1
  export RELEASE_TESTING=1
  dzil build
  rsync -avp My-Project-Version/ .build/
  cd .build;
  perl Makefile.PL
  make
  prove -l -r xt</code></pre><p>Except for the fact it's built directly in a subdir of .build (like .build/ASDF123).</p><p>A build that fails tests will be left behind for analysis, and dzil will exit a non-zero value. If the tests are successful, the build directory will be removed and dzil will exit with status 0.</p><p>You can also use 'xt' as an alias for 'xtest':</p><pre><code>  dzil xt</code></pre><p>If you provide one or more filenames on the command line, only those tests will be run (however deeply they are nested).</p><pre><code>  dzil xtest pod-spell.t</code></pre><p>Arguments are turned into regexp patterns, so you can do any sort of partial match you want:</p><pre><code>  dzil xtest author/    # just the author tests
  dzil xtest spell      # a test with 'spell' in the path</code></pre><p>There is no need to add anything to dist.ini -- installation of this module is sufficient to make the command available.</p><h2>OPTIONS</h2> <h3>--no-author</h3>
<p>This will run the test suite without setting AUTHOR_TESTING</p> <h3>--no-release</h3>
<p>This will run the test suite without setting RELEASE_TESTING</p> <h3>--automated</h3>
<p>This will run the test suite with AUTOMATED_TESTING=1</p> <h3>--all</h3>
<p>Equivalent to --release --automated --author</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2016 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
