---
title: "Perinci::CmdLine::Manual::HowTo::Debugging(3)"
name: "perinci-cmdline-manual-howto-debugging"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perinci-cmdline-manual-howto-debugging/"
description: "Perinci::CmdLine::Manual::HowTo::Debugging – How-to guides related to debugging"
---

<p>Perinci::CmdLine::Manual::HowTo::Debugging – How-to guides related to debugging</p> <h2>VERSION</h2>
<p>This document describes version 2.000.2 of Perinci::CmdLine::Manual::HowTo::Debugging (from Perl distribution Perinci-CmdLine), released on 2026-03-30.</p> <h2>DESCRIPTION</h2>
<p>If you encounter issues with Perinci::CmdLine, you can try these things to aid with debugging:</p>
<p><b>Increase log level.</b> Perinci::CmdLine uses Log::ger. If your command-line object is instantiated with &quot;log&quot; attribute set to true, you just need to specify &quot;--verbose&quot;, &quot;--debug&quot;, or &quot;--trace&quot; command-line options to see more logging statements:</p>

<pre> % your-cli --verbose ...
 % your-cli --debug ...
 % your-cli --trace ...
 % your-cli --log-level trace ... ;# ditto
</pre>
<p>If your command-line object is not instantiated with &quot;log&quot; attribute set to true, you can enable logging with:</p>

<pre> % PERL5OPT=-MLog::ger::Screen LOG_LEVEL=info your-cli ...
 % PERL5OPT=-MLog::ger::Screen DEBUG=1 your-cli ...
 % PERL5OPT=-MLog::ger::Screen TRACE=1 your-cli ...
</pre>
<p><b>Dump parsed arguments, internal data structures.</b> If seeing log statements does not give clue, you can try dumping various data structures. This can be done with plugins. For example, to dump parsed command-line arguments after validation and then exit, you can use the following command (setting log level to trace is helpful to see the program flow and at what points the plugins are triggered):</p>

<pre> % PERINCI_CMDLINE_PLUGINS=-DumpArgs,-Exit@after_validate_args your-cli --trace ...
</pre>
<p><b>Logging other components.</b> See Log::ger::For::LWP, Log::ger::For::HTTP::Tiny, Log::ger::For::DBI, Log::ger::DBI::Query.</p> <h2>HOMEPAGE</h2>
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
