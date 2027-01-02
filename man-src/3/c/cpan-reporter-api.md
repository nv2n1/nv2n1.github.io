---
title: "CPAN::Reporter::API(3)"
name: "cpan-reporter-api"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-reporter-api/"
description: "CPAN::Reporter::API – Programmer's interface to CPAN::Reporter"
---

<p>CPAN::Reporter::API – Programmer's interface to CPAN::Reporter</p> <h2>VERSION</h2>
<p>version 1.2020</p> <h2>FUNCTIONS</h2>
<p>CPAN::Reporter provides only a few public function for use within CPAN.pm. They are not imported during &quot;use&quot;. Ordinary users will never need them.</p> <h3>configure()</h3>
<pre>  CPAN::Reporter::configure();
</pre>
<p>Prompts the user to edit configuration settings stored in the CPAN::Reporter &quot;config.ini&quot; file. It will create the configuration file if it does not exist. It is automatically called by CPAN.pm when initializing the 'test_report' option, e.g.:</p>

<pre>  cpan&gt; o conf init test_report
</pre> <h3>record_command()</h3>
<pre>  ($output, $exit_value) = CPAN::Reporter::record_command( $cmd, $secs );
</pre>
<p>Takes a command to be executed via <b>system()</b>, but wraps and tees it to show the output to the console, capture the output, and capture the exit code. Returns an array reference of output lines (merged STDOUT and STDERR) and the return value from <b>system()</b>. Note that this is $?, so the actual exit value of the command will need to be extracted as described in perlvar.</p>
<p>If the command matches /\b(?:Makefile|Build)\.PL\b/, then Devel::Autoflush is added to &quot;PERL5OPT&quot; to force autoflushing of user prompts.</p>
<p>If the command includes a pipe character ('|'), only the part of the command prior to the pipe will be wrapped and teed. The pipe will be applied to the execution of the wrapper script. This is essential to capture the exit value of the command and should be otherwise transparent.</p>
<p>If a non-zero $secs argument is provided, the command will be run with a timeout of $secs (seconds) if the appropriate process management modules are available. On Win32, Win32::Job must be available; on Unix, Proc::Killfam must be available. Otherwise, code will fall-back to running without a timeout.</p>
<p>Also, on Win32, the first space-separated element of the command must be absolute, or else &quot;.exe&quot; will be appended and the PATH searched for a matching command.</p>
<p>If the attempt to record fails, a warning will be issued and one or more of $output or $exit_value will be undefined.</p> <h3>grade_make()</h3>
<pre>  CPAN::Reporter::grade_make( $dist, $command, \@output, $exit);
</pre>
<p>Given a CPAN::Distribution object, the system command used to build the distribution (e.g. &quot;make&quot;, &quot;perl Build&quot;), an array of lines of output from the command and the exit value from the command, grade_make() determines a grade for this stage of distribution installation. If the grade is &quot;pass&quot;, grade_make() does <b>not</b> send a CPAN Testers report for this stage and returns true to signal that the build was successful. Otherwise, a CPAN Testers report is sent and grade_make() returns false.</p> <h3>grade_PL()</h3>
<pre>  CPAN::Reporter::grade_PL( $dist, $command, \@output, $exit);
</pre>
<p>Given a CPAN::Distribution object, the system command used to run Makefile.PL or Build.PL (e.g. &quot;perl Makefile.PL&quot;), an array of lines of output from the command and the exit value from the command, grade_PL() determines a grade for this stage of distribution installation. If the grade is &quot;pass&quot;, grade_PL() does <b>not</b> send a CPAN Testers report for this stage and returns true to signal that the Makefile.PL or Build.PL ran successfully. Otherwise, a CPAN Testers report is sent and grade_PL() returns false.</p> <h3>grade_test()</h3>
<pre>  CPAN::Reporter::grade_test( $dist, $command, \@output, $exit);
</pre>
<p>Given a CPAN::Distribution object, the system command used to run tests (e.g. &quot;make test&quot;), an array of lines of output from testing and the exit value from the system command, grade_test() determines a grade for distribution tests. A CPAN Testers report is then sent unless specified prerequisites were not satisfied, in which case the report is discarded. This function returns true if the grade is &quot;pass&quot; or &quot;unknown&quot; and returns false, otherwise.</p> <h3>test() -- DEPRECATED</h3>
<pre>  CPAN::Reporter::test( $cpan_dist, $system_command );
</pre>
<p>This function is maintained for backwards compatibility. It effectively wraps the functionality of record_command() and grade_test() into a single function call. It takes a CPAN::Distribution object and the system command to run distribution tests.</p> <h2>SEE ALSO</h2>
<ul> <li>CPAN::Reporter</li> <li>CPAN::Reporter::Config</li> <li>CPAN::Reporter::FAQ</li>
</ul> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2023 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
