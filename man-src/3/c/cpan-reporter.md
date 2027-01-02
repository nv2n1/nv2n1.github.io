---
title: "CPAN::Reporter(3)"
name: "cpan-reporter"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-reporter/"
description: "CPAN::Reporter – Adds CPAN Testers reporting to CPAN.pm"
---

<p>CPAN::Reporter – Adds CPAN Testers reporting to CPAN.pm</p> <h2>VERSION</h2>
<p>version 1.2020</p> <h2>SYNOPSIS</h2>
<p>From the CPAN shell:</p><pre><code>  cpan&gt; install Task::CPAN::Reporter
  cpan&gt; reload cpan
  cpan&gt; o conf init test_report</code></pre><p>Installing Task::CPAN::Reporter will pull in additional dependencies that new CPAN Testers will need.</p><p>Advanced CPAN Testers with custom Test::Reporter::Transport setups may wish to install only CPAN::Reporter, which has fewer dependencies.</p><h2>DESCRIPTION</h2>
<p>The CPAN Testers project captures and analyzes detailed results from building and testing CPAN distributions on multiple operating systems and multiple versions of Perl. This provides valuable feedback to module authors and potential users to identify bugs or platform compatibility issues and improves the overall quality and value of CPAN.</p>
<p>One way individuals can contribute is to send a report for each module that they test or install. CPAN::Reporter is an add-on for the CPAN.pm module to send the results of building and testing modules to the CPAN Testers project. Full support for CPAN::Reporter is available in CPAN.pm as of version 1.92.</p> <h2>GETTING STARTED</h2> <h3>Installation</h3>
<p>The first step in using CPAN::Reporter is to install it using whatever version of CPAN.pm is already installed. CPAN.pm will be upgraded as a dependency if necessary.</p>

<pre>  cpan&gt; install CPAN::Reporter
</pre>
<p>If CPAN.pm was upgraded, it needs to be reloaded.</p>

<pre>  cpan&gt; reload cpan
</pre> <h3>Configuration</h3>
<p>If upgrading from a very old version of CPAN.pm, users may be prompted to renew their configuration settings, including the 'test_report' option to enable CPAN::Reporter.</p>
<p>If not prompted automatically, users should manually initialize CPAN::Reporter support. After enabling CPAN::Reporter, CPAN.pm will automatically continue with interactive configuration of CPAN::Reporter options.</p>

<pre>  cpan&gt; o conf init test_report
</pre>
<p>Users will need to enter an email address in one of the following formats:</p>

<pre>  johndoe@example.com
  John Doe &lt;johndoe@example.com&gt;
  &quot;John Q. Public&quot; &lt;johnqpublic@example.com&gt;
</pre>
<p>Users that are new to CPAN::Reporter should accept the recommended values for other configuration options.</p>
<p>Users will be prompted to create a <i>Metabase profile</i> file that uniquely identifies their test reports. See &quot;The Metabase&quot; below for details.</p>
<p>After completing interactive configuration, be sure to commit (save) the CPAN configuration changes.</p>

<pre>  cpan&gt; o conf commit
</pre>
<p>See CPAN::Reporter::Config for advanced configuration settings.</p>
<p><i>The Metabase</i></p>
<p>CPAN::Reporter sends test reports to a server known as the Metabase. This requires an active Internet connection and a profile file. To create the profile, users will need to run &quot;metabase-profile&quot; from a terminal window and fill the information at the prompts. This will create a file called &quot;metabase_id.json&quot; in the current directory. That file should be moved to the &quot;.cpanreporter&quot; directory inside the user's home directory.</p>
<p>Users with an existing metabase profile file (e.g. from another machine), should copy it into the &quot;.cpanreporter&quot; directory instead of creating a new one. Profile files may be located outside the &quot;.cpanreporter&quot; directory by following instructions in CPAN::Reporter::Config.</p>
<p><i>Default Test Comments</i></p>
<p>This module puts default text into the &quot;TESTER COMMENTS&quot; section, typically, &quot;none provided&quot; if doing interactive testing, or, if doing smoke testing that sets C&lt;$ENV{AUTOMATED_TESTING}&gt; to a true value, &quot;this report is from an automated smoke testing program and was not reviewed by a human for accuracy.&quot; If C&lt;CPAN::Reporter&gt; is configured to allow editing of the report, this can be edited during submission.</p>
<p>If you wish to override the default comment, you can create a file named C&lt;comment.txt&gt; in the configuration directory (typically &quot;.cpanreporter&quot; under the user's home directory), with the default comment you would like to appear.</p>
<p>Note that if your test is an automated smoke test (C&lt;$ENV{AUTOMATED_TESTING}&gt; is set to a true value), the smoke test notice (&quot;this report is from an automated smoke testing program and was not reviewed by a human for accuracy&quot;) is included along with a blank line before your C&lt;comment.txt&gt;, so that it is always possible to distinguish automated tests from non-automated tests that use this module.</p> <h3>Using CPAN::Reporter</h3>
<p>Once CPAN::Reporter is enabled and configured, test or install modules with CPAN.pm as usual.</p>
<p>For example, to test the File::Marker module:</p>

<pre>  cpan&gt; test File::Marker
</pre>
<p>If a distribution's tests fail, users will be prompted to edit the report to add additional information that might help the author understand the failure.</p> <h2>UNDERSTANDING TEST GRADES</h2>
<p>CPAN::Reporter will assign one of the following grades to the report:</p>
<ul> <li>&quot;pass&quot; -- distribution built and tested correctly</li> <li>&quot;fail&quot; -- distribution failed to test correctly</li> <li>&quot;unknown&quot; -- distribution failed to build, had no test suite or outcome was inconclusive</li> <li>&quot;na&quot; --- distribution is not applicable to this platform and/or version of Perl</li>
</ul>
<p>In returning results of the test suite to CPAN.pm, &quot;pass&quot; and &quot;unknown&quot; are considered successful attempts to &quot;make test&quot; or &quot;Build test&quot; and will not prevent installation. &quot;fail&quot; and &quot;na&quot; are considered to be failures and CPAN.pm will not install unless forced.</p>
<p>An error from Makefile.PL/Build.PL or make/Build will also be graded as &quot;unknown&quot; and a failure will be signaled to CPAN.pm.</p>
<p>If prerequisites specified in &quot;Makefile.PL&quot; or &quot;Build.PL&quot; are not available, no report will be generated and a failure will be signaled to CPAN.pm.</p> <h2>PRIVACY WARNING</h2>
<p>CPAN::Reporter includes information in the test report about environment variables and special Perl variables that could be affecting test results in order to help module authors interpret the results of the tests. This includes information about paths, terminal, locale, user/group ID, installed toolchain modules (e.g. ExtUtils::MakeMaker) and so on.</p>
<p>These have been intentionally limited to items that should not cause harmful personal information to be revealed -- it does <i>not</i> include your entire environment. Nevertheless, please do not use CPAN::Reporter if you are concerned about the disclosure of this information as part of your test report.</p>
<p>Users wishing to review this information may choose to edit the report prior to sending it.</p> <h2>BUGS</h2>
<p>Using command_timeout on Linux may cause problems. See &lt;https://rt.cpan.org/Ticket/Display.html?id=62310&gt;</p>
<p>Please report any bugs or feature using the CPAN Request Tracker. Bugs can be submitted through the web interface at &lt;http://rt.cpan.org/Dist/Display.html?Queue=CPAN-Reporter&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>SEE ALSO</h2>
<p>Information about CPAN::Testers:</p>
<ul> <li>CPAN::Testers -- overview of CPAN Testers architecture stack</li> <li>&lt;http://www.cpantesters.org&gt; -- project home with all reports</li> <li>&lt;http://wiki.cpantesters.org&gt; -- documentation and wiki</li>
</ul>
<p>Additional Documentation:</p>
<ul> <li>CPAN::Reporter::Config -- advanced configuration settings</li> <li>CPAN::Reporter::FAQ -- hints and tips</li>
</ul> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;https://github.com/cpan-testers/CPAN-Reporter/issues&gt;. You will be notified automatically of any progress on your issue.</p> <h3>Source Code</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;https://github.com/cpan-testers/CPAN-Reporter&gt;</p>

<pre>  git clone https://github.com/cpan-testers/CPAN-Reporter.git
</pre> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Alexandr Ciornii &lt;alexchorny@gmail.com&gt;</li> <li>Breno G. de Oliveira &lt;garu@cpan.org&gt;</li> <li>Christian Walde &lt;walde.christian@googlemail.com&gt;</li> <li>David Cantrell &lt;david@cantrell.org.uk&gt;</li> <li>Ed J &lt;mohawk2@users.noreply.github.com&gt;</li> <li>Graham Knop &lt;haarg@haarg.org&gt;</li> <li>Håkon Hægland &lt;hakon.hagland@gmail.com&gt;</li> <li>James E Keenan &lt;jkeenan@cpan.org&gt;</li> <li>J. Maslak &lt;jmaslak@antelope.net&gt;</li> <li>José Joaquín Atria &lt;jjatria@cpan.org&gt;</li> <li>Kent Fredric &lt;kentfredric@gmail.com&gt;</li> <li>Leon Timmermans &lt;fawaka@gmail.com&gt;</li> <li>Matthew Musgrove &lt;mr.muskrat@gmail.com&gt;</li> <li>Patrice Clement &lt;monsieurp@gentoo.org&gt;</li> <li>Reini Urban &lt;rurban@cpanel.net&gt;</li> <li>Scott Wiersdorf &lt;scott@perlcode.org&gt;</li> <li>Slaven Rezic &lt;slaven@rezic.de&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2023 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
