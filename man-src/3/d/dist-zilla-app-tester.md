---
title: "Dist::Zilla::App::Tester(3)"
name: "dist-zilla-app-tester"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-app-tester/"
description: "Dist::Zilla::App::Tester – testing library for Dist::Zilla::App"
---

<p>Dist::Zilla::App::Tester – testing library for Dist::Zilla::App</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>DESCRIPTION</h2>
<p>This module exports only one function, &quot;test_dzil&quot;.</p> <h3>&quot;test_dzil&quot;</h3>
<p>This function is used to test Dist::Zilla::App. It receives two mandatory options. The first is the path to a Dist::Zilla-based distribution. The second, an array reference to a list of arguments.</p>
<p>The third optional argument is a hash reference, with further options. At the moment the only supported option is c&lt;tempdir&gt;.</p>
<p>It returns a Dist::Zilla::App::Tester::Result, that inherits from App::Cmd::Tester::Result. Typical methods called from this result are:</p>
<dl> 
<dt>&quot;output&quot;</dt> 
<dd>The output of running dzil;</dd> 
<dt>&quot;tempdir&quot;</dt> 
<dd>The folder used for temporary files.</dd> 
<dt>&quot;build_dir&quot;</dt> 
<dd>The folder where the distribution was built.</dd>
</dl> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
