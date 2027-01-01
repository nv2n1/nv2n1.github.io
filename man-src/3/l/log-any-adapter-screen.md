---
title: "Log::Any::Adapter::Screen(3)"
name: "log-any-adapter-screen"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-any-adapter-screen/"
description: "Log::Any::Adapter::Screen – (ADOPTME) Send logs to screen, with colors and some other features"
---

<p>Log::Any::Adapter::Screen – (ADOPTME) Send logs to screen, with colors and some other features</p> <h2>VERSION</h2>
<p>This document describes version 0.141 of Log::Any::Adapter::Screen (from Perl distribution Log-Any-Adapter-Screen), released on 2023-11-21.</p> <h2>SYNOPSIS</h2>
<pre><code> use Log::Any::Adapter;
 Log::Any::Adapter-&gt;set('Screen',
     # min_level =&gt; 'debug', # default is 'warning'
     # colors    =&gt; { trace =&gt; 'bold yellow on_gray', ... }, # customize colors
     # use_color =&gt; 1, # force color even when not interactive
     # stderr    =&gt; 0, # print to STDOUT instead of the default STDERR
     # formatter =&gt; sub { "LOG: $_[1]" }, # default none
 );</code></pre><h2>DESCRIPTION</h2>
<p>This Log::Any adapter prints log messages to screen (STDERR/STDOUT). The messages are colored according to level (unless coloring is turned off). It has a few other features: allow passing formatter, allow setting level from some environment variables, add prefix/timestamps.</p>
<p>Parameters:</p>
<ul> <li>min_level =&gt; STRING</li> <li>log_level =&gt; STRING <p>Set logging level. Default is warning. If LOG_LEVEL environment variable is set, it will be used instead. If TRACE environment variable is set to true, level will be set to 'trace'. If DEBUG environment variable is set to true, level will be set to 'debug'. If VERBOSE environment variable is set to true, level will be set to 'info'.If QUIET environment variable is set to true, level will be set to 'error'.</p> <p>Log::Any adapters use parameter &quot;log_level&quot; instead of &quot;min_level&quot;. If both are present &quot;min_level&quot; takes precedence.</p> </li> <li>use_color =&gt; BOOL <p>Whether to use color or not. Default is true only when running interactively (-t STDOUT returns true).</p> </li> <li>colors =&gt; HASH <p>Customize colors. Hash keys are the logging methods, hash values are colors supported by Term::ANSIColor.</p> <p>The default colors are:</p>  <pre> method/level                 color
 ------------                 -----
 trace                        yellow
 debug                        (none, terminal default)
 info, notice                 green
 warning                      bold blue
 error                        magenta
 critical, alert, emergency   red
    </pre> </li> <li>stderr =&gt; BOOL <p>Whether to print to STDERR, default is true. If set to 0, will print to STDOUT instead.</p> </li> <li>formatter =&gt; CODEREF <p>Allow formatting message. If defined, message will be passed before being colorized. Coderef will be passed:</p>  <pre> ($self, $message)
    </pre> <p>and is expected to return the formatted message.</p> <p>The default formatter can optionally prefix the message with extra stuffs, depending on the content of LOG_PREFIX environment variable, such as: elapsed time (e.g. &quot;[0.023ms]&quot;) if LOG_PREFIX is &quot;elapsed&quot;.</p> <p>NOTE: Log::Any 1.00+ now has a proxy object which allows formatting/customization of message before it is sent to adapter(s), so formatting does not have to be done on a per-adapter basis. As an alternative to this attribute, you can also consider using the proxy object or the (upcoming?) global proxy object.</p> </li> <li>default_level =&gt; STR (default: warning) <p>If no level-setting environment variables are defined, will default to this level.</p> </li>
</ul> <h2>ENVIRONMENT</h2> <h3>NO_COLOR</h3>
<p>If defined, will disable color. Consulted before &quot;COLOR&quot;.</p> <h3>COLOR</h3>
<p>Can be set to 0 to explicitly disable colors. The default is to check for &quot;&lt;-t STDOUT&quot;&gt;.</p> <h3>LOG_LEVEL =&gt; str</h3> <h3>QUIET =&gt; bool</h3> <h3>VERBOSE =&gt; bool</h3> <h3>DEBUG =&gt; bool</h3> <h3>TRACE =&gt; bool</h3>
<p>These environment variables can set the default for &quot;min_level&quot;. See documentation about &quot;min_level&quot; for more details.</p> <h3>LOG_PREFIX =&gt; str</h3>
<p>The default formatter groks these variables. See documentation about &quot;formatter&quot; about more details.</p> <h2>HOMEPAGE</h2>
<p>Please visit the project's homepage at &lt;https://metacpan.org/release/Log-Any-Adapter-Screen&gt;.</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/perlancar/perl-Log-Any-Adapter-Screen&gt;.</p> <h2>SEE ALSO</h2>
<p>Originally inspired by Log::Log4perl::Appender::ScreenColoredLevel. The old name for this adapter is Log::Any::Adapter::ScreenColoredLevel but at some point I figure using a shorter name is better for my fingers.</p>
<p>Log::Any</p>
<p>Log::Log4perl::Appender::ScreenColoredLevel</p>
<p>Term::ANSIColor</p> <h2>AUTHOR</h2>
<p>perlancar &lt;perlancar@cpan.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Mikko Koivunalho &lt;mikkoi@cpan.org&gt;</li> <li>Steven Haryanto &lt;stevenharyanto@gmail.com&gt;</li>
</ul> <h2>CONTRIBUTING</h2>
<p>To contribute, you can send patches by email/via RT, or send pull requests on GitHub.</p>
<p>Most of the time, you don't need to build the distribution yourself. You can simply modify the code, then test via:</p>

<pre> % prove -l
</pre>
<p>If you want to build the distribution (e.g. to try to install it locally on your system), you can install Dist::Zilla, Dist::Zilla::PluginBundle::Author::PERLANCAR, Pod::Weaver::PluginBundle::Author::PERLANCAR, and sometimes one or two other Dist::Zilla- and/or Pod::Weaver plugins. Any additional steps required beyond that are considered a bug and can be reported to me.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2023, 2018, 2016, 2015, 2014, 2012, 2011 by perlancar &lt;perlancar@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Log-Any-Adapter-Screen&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p>
