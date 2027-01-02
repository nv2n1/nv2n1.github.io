---
title: "Dist::Zilla::Plugin::PodCoverageTests(3)"
name: "dist-zilla-plugin-podcoveragetests"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-podcoveragetests/"
description: "Dist::Zilla::Plugin::PodCoverageTests – a author test for Pod coverage"
---

<p>Dist::Zilla::Plugin::PodCoverageTests – a author test for Pod coverage</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>SYNOPSIS</h2>
<pre><code>    # Add this line to dist.ini
    [PodCoverageTests]
    # Run this in the command line to test for POD coverage:
    $ dzil test --release</code></pre><h2>DESCRIPTION</h2>
<p>This is an extension of Dist::Zilla::Plugin::InlineFiles, providing the following files:</p>

<pre>  xt/author/pod-coverage.t - a standard Test::Pod::Coverage test
</pre>
<p>This test uses Pod::Coverage::TrustPod to check your Pod coverage. This means that to indicate that some subs should be treated as covered, even if no documentation can be found, you can add:</p>

<pre>  =for Pod::Coverage sub_name other_sub this_one_too
</pre>
<p>Test::Pod::Coverage 1.08 and Pod::Coverage::TrustPod will be added as &quot;develop requires&quot; dependencies.</p>
<p>One can run the release tests by invoking &quot;dzil test --release&quot;.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
