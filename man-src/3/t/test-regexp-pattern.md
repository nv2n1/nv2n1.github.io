---
title: "Test::Regexp::Pattern(3)"
name: "test-regexp-pattern"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-regexp-pattern/"
description: "Test::Regexp::Pattern – Test Regexp::Pattern patterns"
---

<p>Test::Regexp::Pattern – Test Regexp::Pattern patterns</p> <h2>VERSION</h2>
<p>This document describes version 0.010 of Test::Regexp::Pattern (from Perl distribution Test-Regexp-Pattern), released on 2022-07-24.</p> <h2>SYNOPSIS</h2>
<p>To check all regexp patterns in a module:</p><pre><code> use Test::Regexp::Pattern;
 regexp_patterns_in_module_ok("Foo::Bar", {opt =&gt; ...}, $msg);</code></pre><p>Alternatively, you can check all regexp patterns in all modules in a distro:</p><pre><code> # save in release-regexp-pattern.t, put in distro's t/ subdirectory
 use Test::More;
 plan skip_all =&gt; "Not release testing" unless $ENV{RELEASE_TESTING};
 eval "use Test::Regexp::Pattern";
 plan skip_all =&gt; "Test::Regexp::Pattern required for testing Regexp::Pattern patterns" if $@;
 regexp_patterns_in_all_modules_ok({opt =&gt; ...}, $msg);</code></pre><h2>DESCRIPTION</h2>
<p>This module performs various checks on a module's Regexp::Pattern patterns. It is recommended that you include something like the above &quot;release-regexp-pattern.t&quot; in your distribution if you add regexp patterns to your code. If you use Dist::Zilla to build your distribution, there is a [Regexp::Pattern] plugin which automatically adds this release test file during build.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Some code taken from Test::Pod::Coverage by Andy Lester.</p> <h2>FUNCTIONS</h2>
<p>All these functions are exported by default.</p> <h3>regexp_patterns_in_module_ok($module [, \%opts ] [, $msg])</h3>
<p>Load $module and perform test for regexp patterns (%RE) in the module.</p>
<p>Available options:</p>
<dl> 
<dt>•</dt> 
<dd>test_examples =&gt; bool (default: 1)</dd>
</dl> <h3>regexp_patterns_in_all_modules_ok([ \%opts ] [, $msg])</h3>
<p>Look for modules in directory &quot;lib&quot; (or &quot;blib&quot; instead, if it exists), and run &quot;regexp_patterns_in_module_ok()&quot; against each of them.</p>
<p>Options are the same as in &quot;regexp_patterns_in_module_ok()&quot;.</p> <h2>HOMEPAGE</h2>
<p>Please visit the project's homepage at &lt;https://metacpan.org/release/Test-Regexp-Pattern&gt;.</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/perlancar/perl-Test-Regexp-Pattern&gt;.</p> <h2>SEE ALSO</h2>
<p>test-regexp-pattern, a command-line interface for &quot;regexp_patterns_in_all_modules_ok()&quot;.</p>
<p>Regexp::Pattern</p>
<p>Dist::Zilla::Plugin::Regexp::Pattern</p> <h2>AUTHOR</h2>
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
