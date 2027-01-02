---
title: "Test::Routine::Runner(3)"
name: "test-routine-runner"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-routine-runner/"
description: "Test::Routine::Runner – tools for running Test::Routine tests"
---

<p>Test::Routine::Runner – tools for running Test::Routine tests</p> <h2>VERSION</h2>
<p>version 0.032</p> <h2>OVERVIEW</h2>
<p>A Test::Routine::Runner takes a callback for building test instances, then uses it to build instances and run the tests on it. The Test::Routine::Runner interface is still undergoing work, but the Test::Routine::Util exports for running tests, described in Test::Routine, are more stable. Please use those instead, unless you are willing to deal with interface breakage.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
