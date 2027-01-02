---
title: "Test::Routine::Runner::NoSubtest(3)"
name: "test-routine-runner-nosubtest"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-routine-runner-nosubtest/"
description: "Test::Routine::Runner::NoSubtest – tools for running Test::Routine tests (without using a subtest)"
---

<p>Test::Routine::Runner::NoSubtest – tools for running Test::Routine tests (without using a subtest)</p> <h2>VERSION</h2>
<p>version 0.032</p> <h2>OVERVIEW</h2>
<p>This is just a Test::Routine::Runner, but when you call &quot;run&quot;, it won't wrap the whole thing in a subtest. If you use multiple instances of a Test::Routine object in testing -- constructing it with different parameters for several runs, for example -- this will lead to heartache. If your test is just a single run, though, getting rid of that top-level subtest can simplify your life.</p>
<p>Also: if no tests will be run, generally because the &quot;TEST_METHOD&quot; environment variable didn't select them, then a &quot;skip all&quot; will be issued.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
