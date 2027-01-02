---
title: "Progress::Any::Output(3)"
name: "progress-any-output"
section: "3"
letter: "p"
url: "/docs/linux/man/3-progress-any-output/"
description: "Progress::Any::Output – Assign output to progress indicators"
---

<p>Progress::Any::Output – Assign output to progress indicators</p> <h2>VERSION</h2>
<p>This document describes version 0.220 of Progress::Any::Output (from Perl distribution Progress-Any), released on 2022-10-18.</p> <h2>SYNOPSIS</h2>
<p>In your application:</p><pre><code> use Progress::Any::Output;
 Progress::Any::Output-&gt;set('TermProgressBarColor');</code></pre><p>or:</p><pre><code> use Progress::Any::Output 'TermProgressBarColor';</code></pre><p>To give parameters to output:</p><pre><code> use Progress::Any::Output;
 Progress::Any::Output-&gt;set('TermProgressBarColor', width=&gt;50, ...);</code></pre><p>or:</p><pre><code> use Progress::Any::Output 'TermProgressBarColor', width=&gt;50, ...;</code></pre><p>To assign output to a certain (sub)task:</p><pre><code> use Progress::Any::Output -task =&gt; "main.download", 'TermMessage';</code></pre><p>or:</p><pre><code> use Progress::Any::Output;
 Progress::Any::Output-&gt;set({task=&gt;'main.download'}, 'TermMessage');</code></pre><p>To add additional output, use "add()" instead of "set()".</p><h2>DESCRIPTION</h2>
<p>See Progress::Any for overview.</p> <h2>METHODS</h2> <h3>Progress::Any::Output-&gt;set([ \%opts ], $output[, @args]) =&gt; obj</h3>
<p>Set (or replace) output. Will load and instantiate &quot;Progress::Any::Output::$output&quot;. To only set output for a certain (sub)task, set %opts to &quot;{ task =&gt; $task }&quot;. @args will be passed to output module's constructor.</p>
<p>Return the instantiated object.</p>
<p>If $output is an object (a reference, really), it will be used as-is.</p> <h3>Progress::Any::Output-&gt;add([ \%opts ], $output[, @args])</h3>
<p>Like <b>set()</b>, but will add output instead of replace existing one(s).</p> <h2>HOMEPAGE</h2>
<p>Please visit the project's homepage at &lt;https://metacpan.org/release/Progress-Any&gt;.</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/perlancar/perl-Progress-Any&gt;.</p> <h2>SEE ALSO</h2>
<p>Progress::Any</p> <h2>AUTHOR</h2>
<p>perlancar &lt;perlancar@cpan.org&gt;</p> <h2>CONTRIBUTING</h2>
<p>To contribute, you can send patches by email/via RT, or send pull requests on GitHub.</p>
<p>Most of the time, you don't need to build the distribution yourself. You can simply modify the code, then test via:</p>

<pre> % prove -l
</pre>
<p>If you want to build the distribution (e.g. to try to install it locally on your system), you can install Dist::Zilla, Dist::Zilla::PluginBundle::Author::PERLANCAR, Pod::Weaver::PluginBundle::Author::PERLANCAR, and sometimes one or two other Dist::Zilla- and/or Pod::Weaver plugins. Any additional steps required beyond that are considered a bug and can be reported to me.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022, 2020, 2018, 2015, 2014, 2013, 2012 by perlancar &lt;perlancar@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Progress-Any&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p>
