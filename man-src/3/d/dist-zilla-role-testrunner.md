---
title: "Dist::Zilla::Role::TestRunner(3)"
name: "dist-zilla-role-testrunner"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-role-testrunner/"
description: "Dist::Zilla::Role::TestRunner – something used as a delegating agent to 'dzil test'"
---

<p>Dist::Zilla::Role::TestRunner – something used as a delegating agent to 'dzil test'</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>DESCRIPTION</h2>
<p>Plugins implementing this role have their &quot;test&quot; method called when testing. It's passed the root directory of the build test dir and an optional hash reference of arguments. Valid arguments include:</p>
<dl> 
<dt>•</dt> 
<dd>jobs -- if parallel testing is supported, this indicates how many to run at once</dd>
</dl> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>default_jobs</h3>
<p>This attribute is the default value that should be used as the &quot;jobs&quot; argument to the &quot;test&quot; method.</p> <h2>METHODS</h2> <h3>test</h3>
<p>This method should throw an exception on failure.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
