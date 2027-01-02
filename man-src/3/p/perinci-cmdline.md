---
title: "Perinci::CmdLine(3)"
name: "perinci-cmdline"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perinci-cmdline/"
description: "Perinci::CmdLine – Rinci/Riap-based command-line application framework"
---

<p>Perinci::CmdLine – Rinci/Riap-based command-line application framework</p> <h2>VERSION</h2>
<p>This document describes version 2.000.2 of Perinci::CmdLine (from Perl distribution Perinci-CmdLine), released on 2026-03-30.</p> <h2>DESCRIPTION</h2>
<p>Perinci::CmdLine is a Rinci/Riap-based command-line application framework. It has a few implementations; use one depending on your needs.</p>
<ul> <li>Perinci::CmdLine::Plugin</li> <li>Perinci::CmdLine::Inline</li>
</ul>
<p>Use Perinci::CmdLine::Any to automatically choose one of several implementations.</p> <h2>HOMEPAGE</h2>
<p>Please visit the project's homepage at &lt;https://metacpan.org/release/Perinci-CmdLine&gt;.</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/perlancar/perl-Perinci-CmdLine&gt;.</p> <h2>SEE ALSO</h2>
<p>Perinci::CmdLine::Plugin</p>
<p>Perinci::CmdLine::Inline</p>
<p>Perinci::CmdLine::Any</p>
<p>Perinci::CmdLine::Lite and Perinci::CmdLine::Classic, two older implementations.</p> <h2>AUTHOR</h2>
<p>perlancar &lt;perlancar@cpan.org&gt;</p> <h2>CONTRIBUTING</h2>
<p>To contribute, you can send patches by email/via RT, or send pull requests on GitHub.</p>
<p>Most of the time, you don't need to build the distribution yourself. You can simply modify the code, then test via:</p>

<pre> % prove -l
</pre>
<p>If you want to build the distribution (e.g. to try to install it locally on your system), you can install Dist::Zilla, Dist::Zilla::PluginBundle::Author::PERLANCAR, Pod::Weaver::PluginBundle::Author::PERLANCAR, and sometimes one or two other Dist::Zilla- and/or Pod::Weaver plugins. Any additional steps required beyond that are considered a bug and can be reported to me.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by perlancar &lt;perlancar@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Perinci-CmdLine&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p>
