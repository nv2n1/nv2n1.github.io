---
title: "Perinci::CmdLine::Manual::HowTo::Completion(3)"
name: "perinci-cmdline-manual-howto-completion"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perinci-cmdline-manual-howto-completion/"
description: "Perinci::CmdLine::Manual::HowTo::Completion – How-to guides related to completion"
---

<p>Perinci::CmdLine::Manual::HowTo::Completion – How-to guides related to completion</p> <h2>VERSION</h2>
<p>This document describes version 2.000.2 of Perinci::CmdLine::Manual::HowTo::Completion (from Perl distribution Perinci-CmdLine), released on 2026-03-30.</p> <h2>DESCRIPTION</h2>
<p>In a Perinci::CmdLine-based CLI program, shell tab completion is mostly the issue of completing function arguments. A sample Rinci function metadata:</p>

<pre> {
   v =&gt; 1.1,
   summary =&gt; 'A foo utility',
   args =&gt; {
     bar =&gt; { ... },
     baz =&gt; { ... },
   }
 }
</pre>
<p>Function argument names are simple, they are just taken from list of function arguments in the Rinci function metadata:</p>

<pre> % myprog --ba&lt;tab&gt;
 bar      baz
</pre>
<p>Completing function argument values is where the meat is. Completion can come from simple sources like schema:</p>

<pre> bar =&gt; { schema =&gt; ['str', in =&gt; ['one', 'two', 'three']], ... }
 % myprog --bar &lt;tab&gt;
 one      three        two
</pre>
<p>or more complex sources.</p> <h3>Completion from argument schema</h3>
<p>TODO</p> <h3>Completion from configuration</h3>
<p>TODO</p> <h3>Completion from custom completion routine</h3>
<p>TODO</p> <h2>HOMEPAGE</h2>
<p>Please visit the project's homepage at &lt;https://metacpan.org/release/Perinci-CmdLine&gt;.</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/perlancar/perl-Perinci-CmdLine&gt;.</p> <h2>SEE ALSO</h2>
<p>Log::ger</p> <h2>AUTHOR</h2>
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
