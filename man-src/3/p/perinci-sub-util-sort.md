---
title: "Perinci::Sub::Util::Sort(3)"
name: "perinci-sub-util-sort"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perinci-sub-util-sort/"
description: "Perinci::Sub::Util::Sort – Sort routines"
---

<p>Perinci::Sub::Util::Sort – Sort routines</p> <h2>VERSION</h2>
<p>This document describes version 0.472 of Perinci::Sub::Util::Sort (from Perl distribution Perinci-Sub-Util), released on 2023-10-28.</p> <h2>SYNOPSIS</h2>
<pre><code> use Perinci::Sub::Util::Sort qw(sort_args);
 my $meta = {
     v =&gt; 1.1,
     args =&gt; {
         a1 =&gt; { pos=&gt;0 },
         a2 =&gt; { pos=&gt;1 },
         opt1 =&gt; {},
         opt2 =&gt; {},
     },
 };
 my @args = sort_args($meta-&gt;{args}); # ('a1','a2','opt1','opt2')</code></pre><h2>FUNCTIONS</h2> <h3>sort_args(\%args) =&gt; LIST</h3>
<p>Sort argument in args property by pos, then by name.</p> <h2>HOMEPAGE</h2>
<p>Please visit the project's homepage at &lt;https://metacpan.org/release/Perinci-Sub-Util&gt;.</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/perlancar/perl-Perinci-Sub-Util&gt;.</p> <h2>AUTHOR</h2>
<p>perlancar &lt;perlancar@cpan.org&gt;</p> <h2>CONTRIBUTING</h2>
<p>To contribute, you can send patches by email/via RT, or send pull requests on GitHub.</p>
<p>Most of the time, you don't need to build the distribution yourself. You can simply modify the code, then test via:</p>

<pre> % prove -l
</pre>
<p>If you want to build the distribution (e.g. to try to install it locally on your system), you can install Dist::Zilla, Dist::Zilla::PluginBundle::Author::PERLANCAR, Pod::Weaver::PluginBundle::Author::PERLANCAR, and sometimes one or two other Dist::Zilla- and/or Pod::Weaver plugins. Any additional steps required beyond that are considered a bug and can be reported to me.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2023, 2020, 2017, 2016, 2015, 2014 by perlancar &lt;perlancar@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Perinci-Sub-Util&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p>
