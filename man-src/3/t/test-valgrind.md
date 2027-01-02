---
title: "Test::Valgrind(3)"
name: "test-valgrind"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-valgrind/"
description: "Test::Valgrind – Generate suppressions, analyse and test any command with valgrind."
---

<p>Test::Valgrind – Generate suppressions, analyse and test any command with valgrind.</p> <h2>VERSION</h2>
<p>Version 1.19</p> <h2>SYNOPSIS</h2>
<pre><code>    # From the command-line
    perl -MTest::Valgrind leaky.pl
    # From the command-line, snippet style
    perl -MTest::Valgrind -e 'leaky()'
    # In a test file
    use Test::More;
    eval 'use Test::Valgrind';
    plan skip_all =&gt; 'Test::Valgrind is required to test your distribution with valgrind' if $@;
    leaky();
    # In all the test files of a directory
    prove --exec 'perl -Iblib/lib -Iblib/arch -MTest::Valgrind' t/*.t</code></pre><h2>DESCRIPTION</h2>
<p>This module is a front-end to the &quot;Test::Valgrind::*&quot; API that lets you run Perl code through the &quot;memcheck&quot; tool of the &quot;valgrind&quot; memory debugger, to test for memory errors and leaks. If they aren't available yet, it will first generate suppressions for the current &quot;perl&quot; interpreter and store them in the portable flavour of <i>~/.perl/Test-Valgrind/suppressions/$VERSION</i>. The actual run will then take place, and tests will be passed or failed according to the result of the analysis.</p>
<p>The complete API is much more versatile than this. By declaring an appropriate Test::Valgrind::Command class, you can run any executable (that is, not only Perl scripts) under valgrind, generate the corresponding suppressions on-the-fly and convert the analysis result to TAP output so that it can be incorporated into your project's testsuite. If you're not interested in producing TAP, you can output the results in whatever format you like (for example HTML pages) by defining your own Test::Valgrind::Action class.</p>
<p>Due to the nature of perl's memory allocator, this module can't track leaks of Perl objects. This includes non-mortalized scalars and memory cycles. However, it can track leaks of chunks of memory allocated in XS extensions with &quot;Newx&quot; and friends or &quot;malloc&quot;. As such, it's complementary to the other very good leak detectors listed in the &quot;SEE ALSO&quot; section.</p> <h2>METHODS</h2> <h3>&quot;analyse&quot;</h3>
<pre>    Test::Valgrind-&gt;analyse(%options);
</pre>
<p>Run a &quot;valgrind&quot; analysis configured by %options :</p>
<ul> <li>&quot;command =&gt; $command&quot; <p>The Test::Valgrind::Command object (or class name) to use.</p> <p>Defaults to Test::Valgrind::Command::PerlScript.</p> </li> <li>&quot;tool =&gt; $tool&quot; <p>The Test::Valgrind::Tool object (or class name) to use.</p> <p>Defaults to Test::Valgrind::Tool::memcheck.</p> </li> <li>&quot;action =&gt; $action&quot; <p>The Test::Valgrind::Action object (or class name) to use.</p> <p>Defaults to Test::Valgrind::Action::Test.</p> </li> <li>&quot;file =&gt; $file&quot; <p>The file name of the script to analyse.</p> <p>Ignored if you supply your own custom &quot;command&quot;, but mandatory otherwise.</p> </li> <li>&quot;callers =&gt; $number&quot; <p>Specify the maximum stack depth studied when valgrind encounters an error. Raising this number improves granularity.</p> <p>Ignored if you supply your own custom &quot;tool&quot;, otherwise defaults to 24 (the maximum allowed by &quot;valgrind&quot;).</p> </li> <li>&quot;diag =&gt; $bool&quot; <p>If true, print the output of the test script as diagnostics.</p> <p>Ignored if you supply your own custom &quot;action&quot;, otherwise defaults to false.</p> </li> <li>&quot;regen_def_supp =&gt; $bool&quot; <p>If true, forcefully regenerate the default suppression file.</p> <p>Defaults to false.</p> </li> <li>&quot;no_def_supp =&gt; $bool&quot; <p>If true, do not use the default suppression file.</p> <p>Defaults to false.</p> </li> <li>&quot;allow_no_supp =&gt; $bool&quot; <p>If true, force running the analysis even if the suppression files do not refer to any &quot;perl&quot;-related symbol.</p> <p>Defaults to false.</p> </li> <li>&quot;extra_supps =&gt; \@files&quot; <p>Also use suppressions from @files besides &quot;perl&quot;'s.</p> <p>Defaults to empty.</p> </li>
</ul> <h3>&quot;import&quot;</h3>
<pre>    use Test::Valgrind %options;
</pre>
<p>In the parent process, &quot;import&quot; calls &quot;analyse&quot; with the arguments it received itself - except that if no &quot;file&quot; option was supplied, it tries to pick the first caller context that looks like a script. When the analysis ends, it exits with the status returned by the action (for the default TAP-generator action, it's the number of failed tests).</p>
<p>In the child process, it just &quot;return&quot;s so that the calling code is actually run under &quot;valgrind&quot;, albeit two side-effects :</p>
<ul> <li>Perl::Destruct::Level is loaded and the destruction level is set to 3.</li> <li>Autoflush on &quot;STDOUT&quot; is turned on.</li>
</ul> <h2>VARIABLES</h2> <h3>$dl_unload</h3>
<p>When set to true, all dynamic extensions that were loaded during the analysis will be unloaded at &quot;END&quot; time by &quot;dl_unload_file&quot; in DynaLoader.</p>
<p>Since this obfuscates error stack traces, it's disabled by default.</p> <h2>CAVEATS</h2>
<p>Perl 5.8 is notorious for leaking like there's no tomorrow, so the suppressions are very likely not to be complete on it. You also have a better chance to get more accurate results if your perl is built with debugging enabled. Using the latest &quot;valgrind&quot; available will also help.</p>
<p>This module is not really secure. It's definitely not taint safe. That shouldn't be a problem for test files.</p>
<p>What your tests output to &quot;STDOUT&quot; and &quot;STDERR&quot; is eaten unless you pass the &quot;diag&quot; option, in which case it will be reprinted as diagnostics.</p> <h2>DEPENDENCIES</h2>
<p>XML::Twig, File::HomeDir, Env::Sanctify, Perl::Destruct::Level.</p> <h2>SEE ALSO</h2>
<p>All the &quot;Test::Valgrind::*&quot; API, including Test::Valgrind::Command, Test::Valgrind::Tool, Test::Valgrind::Action and Test::Valgrind::Session.</p>
<p>The <a href="/docs/linux/man/1-valgrind/">valgrind</a>(1) man page.</p>
<p>Test::LeakTrace.</p>
<p>Devel::Leak, Devel::LeakTrace, Devel::LeakTrace::Fast.</p> <h2>AUTHOR</h2>
<p>Vincent Pit, &quot;&lt;perl at profvince.com&gt;&quot;, &lt;http://www.profvince.com&gt;.</p>
<p>You can contact me by mail or on &quot;irc.perl.org&quot; (vincent).</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-test-valgrind at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Test-Valgrind&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Test::Valgrind
</pre> <h2>ACKNOWLEDGEMENTS</h2>
<p>Rafaël Garcia-Suarez, for writing and instructing me about the existence of Perl::Destruct::Level (Elizabeth Mattijsen is a close second).</p>
<p>H.Merijn Brand, for daring to test this thing.</p>
<p>David Cantrell, for providing shell access to one of his smokers where the tests were failing.</p>
<p>The Debian-perl team, for offering all the feedback they could regarding the build issues they met.</p>
<p>All you people that showed interest in this module, which motivated me into completely rewriting it.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008,2009,2010,2011,2013,2015,2016 Vincent Pit, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
