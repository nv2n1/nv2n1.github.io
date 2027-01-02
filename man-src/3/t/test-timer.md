---
title: "Test::Timer(3)"
name: "test-timer"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-timer/"
description: "Test::Timer – test module to test/assert response times"
---

<p>Test::Timer – test module to test/assert response times</p> <h2>VERSION</h2>
<p>The documentation describes version 2.12 of Test::Timer</p> <h2>FEATURES</h2>
<ul> <li>Test subroutines to implement unit-tests to time that your code executes before a specified threshold</li> <li>Test subroutines to implement unit-tests to time that your code execution exceeds a specified threshold</li> <li>Test subroutine to implement unit-tests to time that your code executes within a specified time frame</li> <li>Supports measurements in seconds</li> <li>Implements configurable alarm signal handler to make sure that your tests do not execute forever</li>
</ul> <h2>SYNOPSIS</h2>
<pre><code>    use Test::Timer;
    time_ok( sub { doYourStuffButBeQuickAboutIt(); }, 1, 'threshold of one second');
    time_atmost( sub { doYourStuffYouHave10Seconds(); }, 10, 'threshold of 10 seconds');
    time_between( sub { doYourStuffYouHave5-10Seconds(); }, 5, 10,
        'lower threshold of 5 seconds and upper threshold of 10 seconds');
    # Will succeed
    time_nok( sub { sleep(2); }, 1, 'threshold of one second');
    time_atleast( sub { sleep(2); }, 2, 'threshold of one second');
    # Will fail after 5 (threshold) + 2 seconds (default alarm)
    time_ok( sub { while(1) { sleep(1); } }, 5, 'threshold of one second');
    $test::Timer::alarm = 6 #default 2 seconds
    # Will fail after 5 (threshold) + 6 seconds (specified alarm)
    time_ok( sub { while(1) { sleep(1); } }, 5, 'threshold of one second');</code></pre><h2>DESCRIPTION</h2>
<p>Test::Timer implements a set of test primitives to test and assert test times from bodies of code.</p>
<p>The key features are subroutines to assert or test the following:</p>
<ul> <li>that a given piece of code does not exceed a specified time limit</li> <li>that a given piece of code takes longer than a specified time limit and does not exceed another</li>
</ul> <h2>EXPORT</h2>
<p>Test::Timer exports:</p>
<ul> <li>time_ok</li> <li>time_nok</li> <li>time_atleast</li> <li>time_atmost</li> <li>time_between</li>
</ul> <h2>SUBROUTINES/METHODS</h2> <h3>time_ok</h3>
<p>Takes the following parameters:</p>
<ul> <li>a reference to a block of code (anonymous sub)</li> <li>a threshold specified as a integer indicating a number of seconds</li> <li>a string specifying a test name</li>
</ul>

<pre>    time_nok( sub { sleep(2); }, 1, 'threshold of one second');
</pre>
<p>If the execution of the code exceeds the threshold specified the test fail with the following diagnostic message</p>

<pre>    Test ran 2 seconds and exceeded specified threshold of 1 seconds
</pre> <h3>time_nok</h3>
<p>The is the inverted variant of time_ok, it passes if the threshold is exceeded and fails if the benchmark of the code is within the specified timing threshold.</p>
<p>The API is the same as for time_ok.</p>

<pre>    time_nok( sub { sleep(1); }, 2, 'threshold of two seconds');
</pre>
<p>If the execution of the code executes below the threshold specified the test fail with the following diagnostic message</p>

<pre>    Test ran 1 seconds and did not exceed specified threshold of 2 seconds
</pre> <h3>time_atmost</h3>
<p>This is <i>syntactic sugar</i> for time_ok</p>

<pre>    time_atmost( sub { doYourStuffButBeQuickAboutIt(); }, 1, 'threshold of one second');
</pre>
<p>If the execution of the code exceeds the threshold specified the test fail with the following diagnostic message</p>

<pre>    Test ran N seconds and exceeded specified threshold of 1 seconds
</pre>
<p>N will be the actual measured execution time of the specified code</p> <h3>time_atleast</h3>
<pre>    time_atleast( sub { doYourStuffAndTakeYourTimeAboutIt(); }, 1, 'threshold of 1 second');
</pre>
<p>The test succeeds if the code takes at least the number of seconds specified by the timing threshold.</p>
<p>If the code executes faster, the test fails with the following diagnostic message</p>

<pre>    Test ran 1 seconds and did not exceed specified threshold of 2 seconds
</pre>
<p>Please be aware that Test::Timer, breaks the execution with an alarm specified to trigger after the specified threshold + 2 seconds (default), so if you expect your execution to run longer, set the alarm accordingly.</p>

<pre>    $Test::Timer::alarm = $my_alarm_in_seconds;
</pre>
<p>See also diagnostics.</p> <h3>time_between</h3>
<p>This method is a more extensive variant of time_atmost and time_ok, you can specify a lower and upper threshold, the code has to execute within this interval in order for the test to succeed</p>

<pre>    time_between( sub { sleep(2); }, 5, 10,
        'lower threshold of 5 seconds and upper threshold of 10 seconds');
</pre>
<p>If the code executes faster than the lower threshold or exceeds the upper threshold, the test fails with the following diagnostic message</p>

<pre>    Test ran 2 seconds and did not execute within specified interval 5 - 10 seconds
</pre>
<p>Or</p>

<pre>    Test ran 12 seconds and did not execute within specified interval 5 - 10 seconds
</pre> <h2>PRIVATE FUNCTIONS</h2> <h3>_runtest</h3>
<p>This is a method to handle the result from _benchmark is initiates the benchmark calling benchmark and based on whether it is within the provided interval true (1) is returned and if not false (0).</p> <h3>_benchmark</h3>
<p>This is the method doing the actual benchmark, if a better method is located this is the place to do the handy work.</p>
<p>Currently Benchmark is used. An alternative could be Devel::Timer, but I do not know this module very well and Benchmark is core, so this is used for now.</p>
<p>The method takes two parameters:</p>
<ul> <li>a code block via a code reference</li> <li>a threshold (the upper threshold, since this is added to the default alarm</li>
</ul> <h3>import</h3>
<p>Test::Builder required import to do some import <i>hokus-pokus</i> for the test methods exported from Test::Timer. Please refer to the documentation in Test::Builder</p> <h2>DIAGNOSTICS</h2>
<p>All tests either fail or succeed, but a few exceptions are implemented, these are listed below.</p>
<ul> <li>Test did not exceed specified threshold, this message is diagnosis for time_atleast and time_nok tests, which do not exceed their specified threshold</li> <li>Test exceeded specified threshold, this message is a diagnostic for time_atmost and time_ok, if the specified threshold is surpassed. <p>This is the key point of the module, either your code is too slow and you should address this or your threshold is too low, in which case you can set it a bit higher and run the test again.</p> </li> <li>Test did not execute within specified interval, this is the diagnostic from time_between, it is the diagnosis if the execution of the code is not between the specified lower and upper thresholds</li> <li>Insufficient parameters, this is the message if a specified test is not provided with the sufficient number of parameters, consult this documentation and correct accordingly</li> <li>Execution exceeded threshold and timed out, the exception is thrown if the execution of tested code exceeds even the alarm, which is default 2 seconds, but can be set by the user or is equal to the upper threshold + 2 seconds <p>The exception results in a diagnostic for the failing test. This is a fail-safe to avoid that code runs forever. If you get this diagnose either your code is too slow and you should address this or it might be error prone. If this is not the case adjust the alarm setting to suit your situation.</p> </li>
</ul> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>This module requires no special configuration or environment.</p>
<p>Tests are sensitive and be configured using environment and configuration files, please see the section on test and quality.</p> <h2>DEPENDENCIES</h2>
<ul> <li>Carp</li> <li>Benchmark</li> <li>Error</li> <li>Test::Builder</li> <li>Test::Builder::Module</li>
</ul> <h2>INCOMPATIBILITIES</h2>
<p>This module holds no known incompatibilities.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>This module holds no known bugs.</p>
<p>The current implementations only use seconds and resolutions should be higher, so the current implementation is limited to seconds as the highest resolution.</p>
<p>On occasion failing tests with CPAN-testers have been observed. This seem to be related to the test-suite being not taking into account that some smoke-testers do not prioritize resources for the test run and that additional processes/jobs are running. The test-suite have been adjusted to accommodate this but these issues might reoccur.</p> <h2>TEST AND QUALITY</h2>
<p>Coverage report for the release described in this documentation (see VERSION).</p>

<pre>    ---------------------------- ------ ------ ------ ------ ------ ------ ------
    File                           stmt   bran   cond    sub    pod   time  total
    ---------------------------- ------ ------ ------ ------ ------ ------ ------
    blib/lib/Test/Timer.pm        100.0  100.0  100.0  100.0  100.0   99.9  100.0
    ...Timer/TimeoutException.pm  100.0    n/a    n/a  100.0  100.0    0.0  100.0
    Total                         100.0  100.0  100.0  100.0  100.0  100.0  100.0
    ---------------------------- ------ ------ ------ ------ ------ ------ ------
</pre>
<p>The Test::Perl::Critic test runs with severity 5 (gentle) for now, please refer to <i>t/critic.t</i> and <i>t/perlcriticrc</i>.</p>
<p>Set TEST_POD to enable Test::Pod test in <i>t/pod.t</i> and Test::Pod::Coverage test in <i>t/pod-coverage.t</i>.</p>
<p>Set TEST_CRITIC to enable Test::Perl::Critic test in <i>t/critic.t</i></p> <h3>CONTINUOUS INTEGRATION</h3>
<p>This distribution uses Travis for continuous integration testing, the Travis reports are public available.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>Test::Benchmark</dd>
</dl> <h2>ISSUE REPORTING</h2>
<p>Please report any bugs or feature requests using GitHub</p>
<dl> 
<dt>•</dt> 
<dd>GitHub Issues &lt;https://github.com/jonasbn/perl-test-timer/issues&gt;</dd>
</dl> <h2>SUPPORT</h2>
<p>You can find (this) documentation for this module with the &quot;perldoc&quot; command.</p>

<pre>    perldoc Test::Timer
</pre>
<p>You can also look for information at:</p>
<ul> <li>Homepage &lt;https://jonasbn.github.io/perl-test-timer/&gt;</li> <li>MetaCPAN &lt;https://metacpan.org/pod/Test-Timer&gt;</li> <li>AnnoCPAN: Annotated CPAN documentation &lt;http://annocpan.org/dist/Test-Timer&gt;</li> <li>CPAN Ratings &lt;http://cpanratings.perl.org/d/Test-Timer&gt;</li>
</ul> <h2>DEVELOPMENT</h2>
<dl> 
<dt>•</dt> 
<dd>GitHub Repository &lt;https://github.com/jonasbn/perl-test-timer&gt;, please see the guidelines for contributing &lt;https://github.com/jonasbn/perl-test-timer/blob/master/CONTRIBUTING.md&gt;.</dd>
</dl> <h2>AUTHOR</h2>
<dl> 
<dt>•</dt> 
<dd>Jonas Bromso (jonasbn) &quot;&lt;jonasbn at cpan.org&gt;&quot;</dd>
</dl> <h2>ACKNOWLEDGEMENTS</h2>
<ul> <li>Mohammad S Anwar (MANWAR), POD corrections PRs #23</li> <li>Erik Johansen (UNIEJO), suggestion for clearing alarm</li> <li>Gregor Herrmann (GREGOA) from the Debian Perl Group, PR #16 fixes to spelling mistakes</li> <li>Nigel Horne (NHORNE), issue #15 suggestion for better assertion in time_atleast</li> <li>Nigel Horne (NHORNE), issue #10/#12 suggestion for improvement to diagnostics</li> <li>p-alik, PR #4 eliminating warnings during test</li> <li>Kent Fredric (KENTNL), PR #7 addressing file permissions</li> <li>Nick Morrott, PR #5 corrections to POD</li> <li>Bartosz Jakubski, reporting issue #3</li> <li>Gabor Szabo (SZABGAB), suggestion for specification of interval thresholds even though this was obsoleted by the later introduced time_between</li> <li>Paul Leonerd Evans (PEVANS), suggestions for time_atleast and time_atmost and the handling of $SIG{ALRM}. Also bug report for addressing issue with Debian packaging resulting in release 0.10</li> <li>brian d foy (BDFOY), for patch to _runtest</li>
</ul> <h2>LICENSE AND COPYRIGHT</h2>
<p>Test::Timer and related modules are (C) by Jonas Bromso (jonasbn) 2007-2021</p>
<p>Test::Timer and related modules are released under the Artistic License 2.0</p>
<p>Used distributions are under copyright of there respective authors and designated licenses</p>
<p>Image used on website &lt;https://jonasbn.github.io/perl-test-timer/&gt; is under copyright by Veri Ivanova &lt;https://unsplash.com/photos/p3Pj7jOYvnM&gt;</p>
