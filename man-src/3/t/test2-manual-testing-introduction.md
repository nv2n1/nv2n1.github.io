---
title: "Test2::Manual::Testing::Introduction(3)"
name: "test2-manual-testing-introduction"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-manual-testing-introduction/"
description: "Test2::Manual::Testing::Introduction – Introduction to testing with Test2."
---

<p>Test2::Manual::Testing::Introduction – Introduction to testing with Test2.</p> <h2>DESCRIPTION</h2>
<p>This tutorial is a beginners introduction to testing. This will take you through writing a test file, making assertions, and running your test.</p> <h2>BOILERPLATE</h2> <h3>THE TEST FILE</h3>
<p>Test files typically are placed inside the &quot;t/&quot; directory, and end with the &quot;.t&quot; file extension.</p>
<p>&quot;t/example.t&quot;:</p>

<pre>    use Test2::V0;
    # Assertions will go here
    done_testing;
</pre>
<p>This is all the boilerplate you need.</p>
<dl> 
<dt>use Test2::V0;</dt> 
<dd>This loads a collection of testing tools that will be described later in the tutorial. This will also turn on &quot;strict&quot; and &quot;warnings&quot; for you.</dd> 
<dt>done_testing;</dt> 
<dd>This should always be at the end of your test files. This tells Test2 that you are done making assertions. This is important as &quot;test2&quot; will assume the test did not complete successfully without this, or some other form of test &quot;plan&quot;.</dd>
</dl> <h3>DIST CONFIG</h3>
<p>You should always list bundles and tools directly. You should not simply list Test2::Suite and call it done, bundles and tools may be moved out of Test2::Suite to their own dists at any time.</p>
<p><i>Dist::Zilla</i></p>

<pre>    [Prereqs / TestRequires]
    Test2::V0 = 0.000060
</pre>
<p><i>ExtUtils::MakeMaker</i></p>

<pre>    my %WriteMakefileArgs = (
      ...,
      &quot;TEST_REQUIRES&quot; =&gt; {
        &quot;Test2::V0&quot; =&gt; &quot;0.000060&quot;
      },
      ...
    );
</pre>
<p><i>Module::Install</i></p>

<pre>    test_requires 'Test2::V0' =&gt; '0.000060';
</pre>
<p><i>Module::Build</i></p>

<pre>    my $build = Module::Build-&gt;new(
        ...,
        test_requires =&gt; {
            &quot;Test2::V0&quot; =&gt; &quot;0.000060&quot;,
        },
        ...
    );
</pre> <h2>MAKING ASSERTIONS</h2>
<p>The most simple tool for making assertions is ok(). ok() lets you assert that a condition is true.</p>

<pre>    ok($CONDITION, &quot;Description of the condition&quot;);
</pre>
<p>Here is a complete &quot;t/example.t&quot;:</p>

<pre>    use Test2::V0;
    ok(1, &quot;1 is true, so this will pass&quot;);
    done_testing;
</pre> <h2>RUNNING THE TEST</h2>
<p>Test files are simply scripts. Just like any other script you can run the test directly with perl. Another option is to use a test &quot;harness&quot; which runs the test for you, and provides extra information and checks the scripts exit value for you.</p> <h3>RUN DIRECTLY</h3>
<pre>    $ perl -Ilib t/example.t
</pre>
<p>Which should produce output like this:</p>

<pre>    # Seeded srand with seed '20161028' from local date.
    ok 1 - 1 is true, so this will pass
    1..1
</pre>
<p>If the test had failed (&quot;ok(0, ...)&quot;) it would look like this:</p>

<pre>    # Seeded srand with seed '20161028' from local date.
    not ok 1 - 0 is false, so this will fail
    1..1
</pre>
<p>Test2 will also set the exit value of the script, a successful run will have an exit value of 0, a failed run will have a non-zero exit value.</p> <h3>USING YATH</h3>
<p>The &quot;yath&quot; command line tool is provided by Test2::Harness which you may need to install yourself from cpan. &quot;yath&quot; is the harness written specifically for Test2.</p>

<pre>    $ yath -Ilib t/example.t
</pre>
<p>This will produce output similar to this:</p>

<pre>    ( PASSED )  job  1    t/example.t
    ================================================================================
    Run ID: 1508027909
    All tests were successful!
</pre>
<p>You can also request verbose output with the &quot;-v&quot; flag:</p>

<pre>    $ yath -Ilib -v t/example.t
</pre>
<p>Which produces:</p>

<pre>    ( LAUNCH )  job  1    example.t
    (  NOTE  )  job  1    Seeded srand with seed '20171014' from local date.
    [  PASS  ]  job  1  + 1 is true, so this will pass
    [  PLAN  ]  job  1    Expected asserions: 1
    ( PASSED )  job  1    example.t
    ================================================================================
    Run ID: 1508028002
    All tests were successful!
</pre> <h3>USING PROVE</h3>
<p>The &quot;prove&quot; command line tool is provided by the Test::Harness module which comes with most versions of perl. Test::Harness is dual-life, which means you can also install the latest version from cpan.</p>

<pre>    $ prove -Ilib t/example.t
</pre>
<p>This will produce output like this:</p>

<pre>    example.t .. ok
    All tests successful.
    Files=1, Tests=1,  0 wallclock secs ( 0.01 usr  0.00 sys +  0.05 cusr  0.00 csys =  0.06 CPU)
    Result: PASS
</pre>
<p>You can also request verbose output with the &quot;-v&quot; flag:</p>

<pre>    $ prove -Ilib -v t/example.t
</pre>
<p>The verbose output looks like this:</p>

<pre>    example.t ..
    # Seeded srand with seed '20161028' from local date.
    ok 1 - 1 is true, so this will pass
    1..1
    ok
    All tests successful.
    Files=1, Tests=1,  0 wallclock secs ( 0.02 usr  0.00 sys +  0.06 cusr  0.00 csys =  0.08 CPU)
    Result: PASS
</pre> <h2>THE &quot;PLAN&quot;</h2>
<p>All tests need a &quot;plan&quot;. The job of a plan is to make sure you ran all the tests you expected. The plan prevents a passing result from a test that exits before all the tests are run.</p>
<p>There are 2 primary ways to set the plan:</p>
<dl> 
<dt><b>done_testing()</b></dt> 
<dd>The most common, and recommended way to set a plan is to add &quot;done_testing&quot; at the end of your test file. This will automatically calculate the plan for you at the end of the test. If the test were to exit early then &quot;done_testing&quot; would not run and no plan would be found, forcing a failure.</dd> 
<dt>plan($COUNT)</dt> 
<dd>The plan() function allows you to specify an exact number of assertions you want to run. If you run too many or too few assertions then the plan will not match and it will be counted as a failure. The primary problem with this way of planning is that you need to add up the number of assertions, and adjust the count whenever you update the test file. <p>plan() must be used before all assertions, or after all assertions, it cannot be done in the middle of making assertions.</p> </dd>
</dl> <h2>ADDITIONAL ASSERTION TOOLS</h2>
<p>The Test2::V0 bundle provides a lot more than ok(), plan(), and done_testing(). The biggest tools to note are:</p>
<dl> 
<dt>is($a, $b, $description)</dt> 
<dd>is() allows you to compare 2 structures and insure they are identical. You can use it for simple string comparisons, or even deep data structure comparisons.  <pre>    is(&quot;foo&quot;, &quot;foo&quot;, &quot;Both strings are identical&quot;);
    is([&quot;foo&quot;, 1], [&quot;foo&quot;, 1], &quot;Both arrays contain the same elements&quot;);
    </pre> </dd> 
<dt>like($a, $b, $description)</dt> 
<dd>like() is similar to is() except that it only checks items listed on the right, it ignores any extra values found on the left.  <pre>    like([1, 2, 3, 4], [1, 2, 3], &quot;Passes, the extra element on the left is ignored&quot;);
    </pre> <p>You can also used regular expressions on the right hand side:</p>  <pre>    like(&quot;foo bar baz&quot;, qr/bar/, &quot;The string matches the regex, this passes&quot;);
    </pre> <p>You can also nest the regexes:</p>  <pre>    like([1, 2, 'foo bar baz', 3], [1, 2, qr/bar/], &quot;This passes&quot;);
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Test2::Manual - Primary index of the manual.</p> <h2>SOURCE</h2>
<p>The source code repository for Test2-Manual can be found at <i>https://github.com/Test-More/test-more/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
