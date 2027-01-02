---
title: "Test::Assertions::Manual(3)"
name: "test-assertions-manual"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-assertions-manual/"
description: "Test::Assertions::Manual – A guide to using Test::Assertions"
---

<p>Test::Assertions::Manual – A guide to using Test::Assertions</p> <h2>DESCRIPTION</h2>
<p>This is a brief guide to how you can use the Test::Assertions module in your code and test scripts. The &quot;Test::Assertions&quot; documentation has a comprehensive list of options.</p> <h2>Unit testing</h2>
<p>To use Test::Assertions for unit testing, import it with the argument &quot;test&quot;:</p>

<pre>        use Test::Assertions qw(test);
</pre>
<p>The output of Test::Assertions in test mode is suitable for collation with Test::Harness. Only the <b>ASSERT()</b> and <b>plan()</b> routines can create any output - all the other routines simply return values.</p> <h3>Planning tests</h3>
<p>Test::Assertions offers a &quot;plan tests&quot; syntax similar to Test::More:</p>

<pre>        plan tests =&gt; 42;
        # Which creates the output:
        1..42
</pre>
<p>If you find having to increment the number at the top of your test script every time you add a test irritating, you can use the automatic, Do What I Mean, form:</p>

<pre>        plan tests;
</pre>
<p>In this case, Test::Assertions will read your code and count the number of ASSERT statements and use this for the expected number of tests. A caveat is that it expects all your ASSERT statements to be executed once only, hence ASSERTs in if and foreach blocks will fool Test::Assertions and you'll have to maintain the count manually in these cases. Furthermore, it uses <b>caller()</b> to get the filename of the code so it may not work if you invoke your program with a relative filename and then change working directory before calling this automatic &quot;plan tests;&quot; form.</p>
<p>Test::Assertions offers a couple of additional functions - <b>only()</b> and <b>ignore()</b> to control which tests will be reported. Usage is as follows:</p>

<pre>        ignore(2, 5) if($^O eq 'MsWin32');
        only(1..10) unless($^O eq 'MsWin32');
</pre>
<p>Note that these won't stop the actual test code from being attempted, but the results won't be reported.</p> <h3>Testing things</h3>
<p>The routines for constructing tests are deliberately ALL CAPS so you can discriminate at a glance between the test and what is being tested. To check something does what expected, use ASSERT:</p>

<pre>        ASSERT(1 == 1);
</pre>
<p>This gives the output:</p>

<pre>        ok 1
</pre>
<p>An optional 2nd arg may be supplied for a comment to label the test:</p>

<pre>        ASSERT(1 == 1, &quot;an example test&quot;);
</pre>
<p>This gives the output:</p>

<pre>        ok 1 (an example test)
</pre>
<p>In the interest of brevity of documentation, I'll omit the 2nd argument from my examples below. For your real-world tests, labelling the output is strongly recommended so when something fails you know what it is.</p>
<p>If you are hopelessly addicted to invoking your tests with an <b>ok()</b> routine, Test::Assertions has a concession for Test::Simple/More junkies:</p>

<pre>        use Test::Assertions qw(test/ok);
        plan tests =&gt; 1;
        ok(1, &quot;ok() works just like ASSERT()&quot;);
</pre> <h3>More complex tests with helper routines</h3>
<p>Most real-world unit tests will need to check data structures returned from an API. The <b>EQUAL()</b> function compares two data structures deeply (a bit like Test::More's eq_array or eq_hash):</p>

<pre>        ASSERT( EQUAL(\@arr, [1,2,3]) );
        ASSERT( EQUAL(\%observed, \%expected) );
</pre>
<p>For routines that return large strings or write to files (e.g. templating), you might want to have your expected output held externally in a file. Test::Assertions provides a few routines to make this easy. EQUALS_FILE compares a string to the contents of a file:</p>

<pre>        ASSERT( EQUALS_FILE($returned, &quot;expected.txt&quot;) );
</pre>
<p>Whereas FILES_EQUAL compares the contents of 2 files:</p>

<pre>        $object_to_test-&gt;write_file(&quot;observed.txt&quot;);
        ASSERT( FILES_EQUAL(&quot;observed.txt&quot;, &quot;expected.txt&quot;) );
        unlink(&quot;observed.txt&quot;); #always clean up so state on 2nd run is same as 1st run
</pre>
<p>If your files contain serialized data structures, e.g. the output of Data::Dumper, you may wish to use <b>do()</b>, or <b>eval()</b> their contents, and use the <b>EQUAL()</b> routine to compare the structures, rather than comparing the serialized forms directly.</p>

<pre>        my $var1 = do('file1.datadump');
        my $var2 = do('file2.datadump');
        ASSERT( EQUAL($var1, $var2), 'serialized versions matched' );
</pre>
<p>The MATCHES_FILE routine compares a string with regex that is read from a file, which is most useful if your string contains dates, timestamps, filepaths, or other items which might change from one run of the test to the next, or across different machines:</p>

<pre>        ASSERT( MATCHES_FILE($string_to_examine, &quot;expected.regex.txt&quot;) );
</pre>
<p>Another thing you are likely to want to test is code raising exceptions with <b>die()</b>. The <b>DIED()</b> function confirms if a coderef raises an exception:</p>

<pre>        ASSERT( DIED(
                sub {
                        $object_to_test-&gt;method(@bad_inputs);
                }
        ));
</pre>
<p>The DIED routine doesn't clobber $@, so you can use this in your test description:</p>

<pre>        ASSERT( DIED(
                sub {
                        $object_to_test-&gt;method(@bad_inputs);
                }
        ), &quot;raises an exception - &quot; . (chomp $@, $@));
</pre>
<p>Occasionally you'll want to check if a perl script simply compiles. Whilst this is no substitute for writing a proper unit test for the script, sometimes it's useful:</p>

<pre>        ASSERT( COMPILES(&quot;somescript.pl&quot;) );
</pre>
<p>An optional second argument forces the code to be compiled under 'strict':</p>

<pre>        ASSERT( COMPILES(&quot;somescript.pl&quot;, 1) );
</pre>
<p>(normally you'll have this in your script anyway).</p> <h3>Aggregating other tests together</h3>
<p>For complex systems you may have a whole tree of unit tests, corresponding to different areas of functionality of the system. For example, there may be a set of tests corresponding to the expression evaluation sublanguage within a templating system. Rather than simply aggregating everything with Test::Harness in one flat list, you may want to aggregate each subtree of related functionality so that the Test::Harness summarisation is across these higher-level units.</p>
<p>Test::Assertions provides two functions to aggregate the output of other tests. These work on result strings (starting with &quot;ok&quot; or &quot;not ok&quot;). ASSESS is the lower-level routine working directly on result strings, ASSESS_FILE runs a unit test script and parses the output. In a scalar context they return a summary result string:</p>

<pre>        @results = ('ok 1', 'not ok 2', 'A comment', 'ok 3');
        print scalar ASSESS(\@results);
</pre>
<p>would result in something like:</p>

<pre>        not ok (1 errors in 3 tests)
</pre>
<p>This output is of course a suitable input to ASSESS so complex hierarchies may be created. In an array context, they return a boolean value and a description which is suitable for feeding into ASSERT (although ASSERT's $;$ prototype means it will ignore the description) :</p>

<pre>        ASSERT ASSESS_FILE(&quot;expr/set_1.t&quot;);
        ASSERT ASSESS_FILE(&quot;expr/set_2.t&quot;);
        ASSERT ASSESS_FILE(&quot;expr/set_3.t&quot;);
</pre>
<p>would generate output such as:</p>

<pre>        ok 1
        ok 2
        ok 3
</pre>
<p>Finally Test::Assertions provides a helper routine to interpret result strings:</p>

<pre>        ($bool, $description) = INTERPRET(&quot;not ok 4 (test four)&quot;);
</pre>
<p>would result in:</p>

<pre>        $bool = 0;
        $description = &quot;test four&quot;;
</pre>
<p>which might be useful for writing your own custom collation code.</p> <h2>Using Test::Assertions for run-time checking</h2>
<p>C programmers often use ASSERT macros to trap runtime &quot;should never happen&quot; errors in their code. You can use Test::Assertions to do this:</p>

<pre>        use Test::Assertions qq(die);
        $rv = some_function();
        ASSERT($rv == 0, &quot;some_function returned a non-zero value&quot;);
</pre>
<p>You can also import Test::Assertions with warn rather than die so that the code continues executing:</p>

<pre>        use constant ASSERTIONS_MODE =&gt; $ENV{ENVIRONMENT} eq 'production'? 'warn' : 'die';
        use Test::Assertions(ASSERTIONS_MODE);
</pre>
<p>Environment variables provide a nice way of switching compile-time behaviour from outside the process.</p> <h3>Minimising overhead</h3>
<p>Importing Test::Assertions with no arguments results in ASSERT statements doing nothing, but unlike ASSERT macros in C where the preprocessor filters this out before compilation, there are 2 types of residual overhead:</p>
<dl> 
<dt>Runtime overhead</dt> 
<dd>When Test::Assertions is imported with no arguments, the ASSERT statement is aliased to an empty sub. There is a small overhead in executing this. In practice, unless you do an ASSERT on every other line, or in a performance-critical loop, you're unlikely to notice the overhead compared to the other work that your code is doing.</dd> 
<dt>Compilation overhead</dt> 
<dd>The Test::Assertions module must be compiled even when it is imported with no arguments. Test::Assertions loads its helper modules on demand and avoids using pragmas to minimise its compilation overhead. Currently Test::Assertions does not go to more extreme measures to cut its compilation overhead in the interests of maintainability and ease of installation.</dd>
</dl>
<p>Both can be minimised by using a constant:</p>

<pre>        use constant ENABLE_ASSERTIONS =&gt; $ENV{ENABLE_ASSERTIONS};
        #Minimise compile-time overhead
        if(ENABLE_ASSERTIONS) {
                require Test::Assertions;
                import Test::Assertions qq(die);
        }
        $rv = some_function();
        
        #Eliminate runtime overhead
        ASSERT($rv == 0, &quot;some_function returned a non-zero value&quot;) if(ENABLE_ASSERTIONS);
</pre>
<p>Unlike Carp::Assert, Test::Assertions does not come with a &quot;built-in&quot; constant (DEBUG in the case of Carp::Assert). Define your own constant, attach it to your own compile-time logic (e.g. env vars) and call it whatever you like.</p> <h3>How expensive is a null ASSERT?</h3>
<p>Here's an indication of the overhead of calling ASSERT when Test::Assertions is imported with no arguments. A comparison is included with Carp::Assert just to show that it's in the same ballpark - we are not advocating one module over the other. As outlined above, using a constant to disable assertions is recommended in performance-critical code.</p>

<pre>        #!/usr/local/bin/perl
        
        use Benchmark;
        use Test::Assertions;
        use Carp::Assert;
        use constant ENABLE_ASSERTIONS =&gt; 0;
        
        #Compare null ASSERT to simple linear algebra statement
        timethis(1e6, sub{
                ASSERT(1); #Test::Assertions
        });
        timethis(1e6, sub{
                assert(1); #Carp::Assert
        });
        timethis(1e6, sub{
                ASSERT(1) if ENABLE_ASSERTIONS;
        });
        timethis(1e6, sub{
                $x=$x*2 + 3;
        });
</pre>
<p>Results on Sun E250 (with 2x400Mhz CPUs) running perl 5.6.1 on solaris 9:</p>

<pre>        Test::Assertions:           timethis 1000000:  3 wallclock secs ( 3.88 usr +  0.00 sys =  3.88 CPU) @ 257731.96/s (n=1000000)
        Carp::Assert:               timethis 1000000:  6 wallclock secs ( 6.08 usr +  0.00 sys =  6.08 CPU) @ 164473.68/s (n=1000000)
        Test::Assertions + const:   timethis 1000000: -1 wallclock secs ( 0.07 usr +  0.00 sys =  0.07 CPU) @ 14285714.29/s (n=1000000) (warning: too few iterations for a reliable count)
        some algebra:               timethis 1000000:  1 wallclock secs ( 2.50 usr +  0.00 sys =  2.50 CPU) @ 400000.00/s (n=1000000)
</pre>
<p>Results for 1.7Ghz pentium M running activestate perl 5.6.1 on win XP:</p>

<pre>        Test::Assertions:           timethis 1000000:  0 wallclock secs ( 0.42 usr +  0.00 sys =  0.42 CPU) @ 2380952.38/s (n=1000000)
        Carp::Assert:               timethis 1000000:  0 wallclock secs ( 0.57 usr +  0.00 sys =  0.57 CPU) @ 1751313.49/s (n=1000000)
        Test::Assertions + const:   timethis 1000000: -1 wallclock secs (-0.02 usr +  0.00 sys = -0.02 CPU) @ -50000000.00/s (n=1000000) (warning: too few iterations for a reliable count)
        some algebra:               timethis 1000000:  0 wallclock secs ( 0.50 usr +  0.00 sys =  0.50 CPU) @ 1996007.98/s (n=1000000)
</pre> <h3>How significant is the compile-time overhead?</h3>
<p>Here's an indication of the compile-time overhead for Test::Assertions v1.050 and Carp::Assert v0.18. The cost of running <b>import()</b> is also included.</p>

<pre>        #!/usr/local/bin/perl
        
        use Benchmark;
        use lib qw(../lib);
        
        timethis(3e2, sub {
                require Test::Assertions;
                delete $INC{&quot;Test/Assertions.pm&quot;};
        });
        
        timethis(3e2, sub {
                require Test::Assertions;
                import Test::Assertions;
                delete $INC{&quot;Test/Assertions.pm&quot;};
        });
        
        timethis(3e2, sub {
                require Carp::Assert;
                delete $INC{&quot;Carp/Assert.pm&quot;};
        });
        
        timethis(3e2, sub {
                require Carp::Assert;
                import Carp::Assert;
                delete $INC{&quot;Carp/Assert.pm&quot;};
        });
</pre>
<p>Results on Sun E250 (with 2x400Mhz CPUs) running perl 5.6.1 on solaris 9:</p>

<pre>        Test::Assertions:           timethis 300:  6 wallclock secs ( 6.19 usr +  0.10 sys =  6.29 CPU) @ 47.69/s (n=300)
        Test::Assertions + import:  timethis 300:  7 wallclock secs ( 6.56 usr +  0.03 sys =  6.59 CPU) @ 45.52/s (n=300)
        Carp::Assert:               timethis 300:  3 wallclock secs ( 2.47 usr +  0.32 sys =  2.79 CPU) @ 107.53/s (n=300)
        Carp::Assert + import:      timethis 300: 41 wallclock secs (40.58 usr +  0.32 sys = 40.90 CPU) @  7.33/s (n=300)
</pre>
<p>Results for 1.7Ghz pentium M running activestate perl 5.6.1 on win XP:</p>

<pre>        Test::Assertions:           timethis 300:  2 wallclock secs ( 1.45 usr +  0.21 sys =  1.66 CPU) @ 180.51/s (n=300)
        Test::Assertions + import:  timethis 300:  2 wallclock secs ( 1.58 usr +  0.29 sys =  1.87 CPU) @ 160.26/s (n=300)
        Carp::Assert:               timethis 300:  1 wallclock secs ( 0.99 usr +  0.26 sys =  1.25 CPU) @ 239.62/s (n=300)
        Carp::Assert + import:      timethis 300:  6 wallclock secs ( 5.42 usr +  0.38 sys =  5.80 CPU) @ 51.74/s (n=300)
</pre>
<p>If using a constant to control compilation is not to your liking, you may want to experiment with SelfLoader or AutoLoader to cut down the compilation overhead further by delaying compilation of some of the subroutines in Test::Assertions (see SelfLoader and AutoLoader for more information) until the first time they are used.</p> <h2>VERSION</h2>
<p>$Revision: 1.10 $ on $Date: 2005/05/04 15:56:39 $</p> <h2>AUTHOR</h2>
<p>John Alden &lt;cpan _at_ bbc _dot_ co _dot_ uk&gt;</p>
