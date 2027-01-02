---
title: "test-regexp-pattern(1)"
name: "test-regexp-pattern"
section: "1"
letter: "t"
url: "/docs/linux/man/1-test-regexp-pattern/"
description: "test-regexp-pattern – Test Regexp::Pattern patterns in all modules of your distro"
---

<p>test-regexp-pattern – Test Regexp::Pattern patterns in all modules of your distro</p> <h2>VERSION</h2>
<p>This document describes version 0.010 of test-regexp-pattern (from Perl distribution Test-Regexp-Pattern), released on 2022-07-24.</p> <h2>SYNOPSIS</h2>
<p>In your distro directory:</p><pre><code> % test-regexp-pattern [options]</code></pre><h2>DESCRIPTION</h2>
<p>This script is a command-line interface for Test::Regexp::Pattern's &quot;regexp_patterns_in_all_modules_ok()&quot; function.</p> <h2>OPTIONS</h2>
<dl> 
<dt>•</dt> 
<dd>-E <p>This sets &quot;test_examples&quot; to 0.</p> </dd>
</dl> <h2>HOMEPAGE</h2>
<p>Please visit the project's homepage at &lt;https://metacpan.org/release/Test-Regexp-Pattern&gt;.</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/perlancar/perl-Test-Regexp-Pattern&gt;.</p> <h2>SEE ALSO</h2>
<p>Test::Regexp::Pattern</p> <h2>AUTHOR</h2>
<p>perlancar &lt;perlancar@cpan.org&gt;</p> <h2>CONTRIBUTING</h2>
<p>To contribute, you can send patches by email/via RT, or send pull requests on GitHub.</p>
<p>Most of the time, you don't need to build the distribution yourself. You can simply modify the code, then test via:</p>

<pre> % prove -l
</pre>
<p>If you want to build the distribution (e.g. to try to install it locally on your system), you can install Dist::Zilla, Dist::Zilla::PluginBundle::Author::PERLANCAR, and sometimes one or two other Dist::Zilla plugin and/or Pod::Weaver::Plugin. Any additional steps required beyond that are considered a bug and can be reported to me.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022, 2020, 2018 by perlancar &lt;perlancar@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Test-Regexp-Pattern&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p>
