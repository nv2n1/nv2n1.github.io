---
title: "Test::Harness(3)"
name: "test-harness"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-harness/"
description: "Test::Harness – Run Perl standard test scripts with statistics"
---

<p>Test::Harness – Run Perl standard test scripts with statistics</p> <h2>VERSION</h2>
<p>Version 3.50</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::Harness;
  runtests(@test_files);</code></pre><h2>DESCRIPTION</h2>
<p>Although, for historical reasons, the Test::Harness distribution takes its name from this module it now exists only to provide TAP::Harness with an interface that is somewhat backwards compatible with Test::Harness 2.xx. If you're writing new code consider using TAP::Harness directly instead.</p>
<p>Emulation is provided for &quot;runtests&quot; and &quot;execute_tests&quot; but the pluggable 'Straps' interface that previous versions of Test::Harness supported is not reproduced here. Straps is now available as a stand alone module: Test::Harness::Straps.</p>
<p>See TAP::Parser, TAP::Harness for the main documentation for this distribution.</p> <h2>FUNCTIONS</h2>
<p>The following functions are available.</p> <h3>runtests( @test_files )</h3>
<p>This runs all the given <i>@test_files</i><i></i> and divines whether they passed or failed based on their output to STDOUT (details above). It prints out each individual test which failed along with a summary report and a how long it all took.</p>
<p>It returns true if everything was ok. Otherwise it will die() with one of the messages in the DIAGNOSTICS section.</p> <h3>execute_tests( tests =&gt; \@test_files, out =&gt; \*FH )</h3>
<p>Runs all the given @test_files (just like runtests()) but doesn't generate the final report. During testing, progress information will be written to the currently selected output filehandle (usually &quot;STDOUT&quot;), or to the filehandle given by the &quot;out&quot; parameter. The <i>out</i> is optional.</p>
<p>Returns a list of two values, $total and $failed, describing the results. $total is a hash ref summary of all the tests run. Its keys and values are this:</p>

<pre>    bonus           Number of individual todo tests unexpectedly passed
    max             Number of individual tests ran
    ok              Number of individual tests passed
    sub_skipped     Number of individual tests skipped
    todo            Number of individual todo tests
    files           Number of test files ran
    good            Number of test files passed
    bad             Number of test files failed
    tests           Number of test files originally given
    skipped         Number of test files skipped
</pre>
<p>If &quot;$total-&gt;{bad} == 0&quot; and &quot;$total-&gt;{max} &gt; 0&quot;, you've got a successful test.</p>
<p>$failed is a hash ref of all the test scripts that failed. Each key is the name of a test script, each value is another hash representing how that script failed. Its keys are these:</p>

<pre>    name        Name of the test which failed
    estat       Script's exit value
    wstat       Script's wait status
    max         Number of individual tests
    failed      Number which failed
    canon       List of tests which failed (as string).
</pre>
<p>$failed should be empty if everything passed.</p> <h2>EXPORT</h2>
<p>&amp;runtests is exported by &quot;Test::Harness&quot; by default.</p>
<p>&amp;execute_tests, $verbose, $switches and $debug are exported upon request.</p> <h2>ENVIRONMENT VARIABLES THAT TAP::HARNESS::COMPATIBLE SETS</h2>
<p>&quot;Test::Harness&quot; sets these before executing the individual tests.</p>
<dl> 
<dt>&quot;HARNESS_ACTIVE&quot;</dt> 
<dd>This is set to a true value. It allows the tests to determine if they are being executed through the harness or by any other means.</dd> 
<dt>&quot;HARNESS_VERSION&quot;</dt> 
<dd>This is the version of &quot;Test::Harness&quot;.</dd>
</dl> <h2>ENVIRONMENT VARIABLES THAT AFFECT TEST::HARNESS</h2>
<dl> 
<dt>&quot;HARNESS_PERL_SWITCHES&quot;</dt> 
<dd>Setting this adds perl command line switches to each test file run. <p>For example, &quot;HARNESS_PERL_SWITCHES=-T&quot; will turn on taint mode. &quot;HARNESS_PERL_SWITCHES=-MDevel::Cover&quot; will run &quot;Devel::Cover&quot; for each test.</p> <p>&quot;-w&quot; is always set. You can turn this off in the test with &quot;BEGIN { $^W = 0 }&quot;.</p> </dd> 
<dt>&quot;HARNESS_TIMER&quot;</dt> 
<dd>Setting this to true will make the harness display the number of milliseconds each test took. You can also use <i>prove</i>'s &quot;--timer&quot; switch.</dd> 
<dt>&quot;HARNESS_VERBOSE&quot;</dt> 
<dd>If true, &quot;Test::Harness&quot; will output the verbose results of running its tests. Setting $Test::Harness::verbose will override this, or you can use the &quot;-v&quot; switch in the <i>prove</i> utility.</dd> 
<dt>&quot;HARNESS_OPTIONS&quot;</dt> 
<dd>Provide additional options to the harness. Currently supported options are:</dd>
</dl> <dl> 
<dt>&quot;j&lt;n&gt;&quot;</dt> 
<dd>Run &lt;n&gt; (default 9) parallel jobs.</dd> 
<dt>&quot;c&quot;</dt> 
<dd>Try to color output. See &quot;new&quot; in TAP::Formatter::Base.</dd> 
<dt>&quot;a&lt;file.tgz&gt;&quot;</dt> 
<dd>Will use TAP::Harness::Archive as the harness class, and save the TAP to &quot;file.tgz&quot;</dd> 
<dt>&quot;fPackage-With-Dashes&quot;</dt> 
<dd>Set the formatter_class of the harness being run. Since the &quot;HARNESS_OPTIONS&quot; is separated by &quot;:&quot;, we use &quot;-&quot; instead.</dd>
</dl> <p>Multiple options may be separated by colons:</p>

<pre>    HARNESS_OPTIONS=j9:c make test
</pre> <dl> 
<dt>&quot;HARNESS_SUBCLASS&quot;</dt> 
<dd>Specifies a TAP::Harness subclass to be used in place of TAP::Harness.</dd> 
<dt>&quot;HARNESS_SUMMARY_COLOR_SUCCESS&quot;</dt> 
<dd>Determines the Term::ANSIColor for the summary in case it is successful. This color defaults to 'green'.</dd> 
<dt>&quot;HARNESS_SUMMARY_COLOR_FAIL&quot;</dt> 
<dd>Determines the Term::ANSIColor for the failure in case it is successful. This color defaults to 'red'.</dd>
</dl> <h2>Taint Mode</h2>
<p>Normally when a Perl program is run in taint mode the contents of the &quot;PERL5LIB&quot; environment variable do not appear in @INC.</p>
<p>Because &quot;PERL5LIB&quot; is often used during testing to add build directories to @INC &quot;Test::Harness&quot; passes the names of any directories found in &quot;PERL5LIB&quot; as -I switches. The net effect of this is that &quot;PERL5LIB&quot; is honoured even in taint mode.</p> <h2>SEE ALSO</h2>
<p>TAP::Harness</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-test-harness at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Test-Harness&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>AUTHORS</h2>
<p>Andy Armstrong &quot;&lt;andy@hexten.net&gt;&quot;</p>
<p>Test::Harness 2.64 (maintained by Andy Lester and on which this module is based) has this attribution:</p>

<pre>    Either Tim Bunce or Andreas Koenig, we don't know. What we know for
    sure is, that it was inspired by Larry Wall's F&lt;TEST&gt; script that came
    with perl distributions for ages. Numerous anonymous contributors
    exist.  Andreas Koenig held the torch for many years, and then
    Michael G Schwern.
</pre> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2007-2011, Andy Armstrong &quot;&lt;andy@hexten.net&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p>
