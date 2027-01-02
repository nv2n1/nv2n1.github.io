---
title: "Test::LectroTest::Compat(3)"
name: "test-lectrotest-compat"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-lectrotest-compat/"
description: "Test::LectroTest::Compat – Use LectroTest property checks in a Test::Simple world"
---

<p>Test::LectroTest::Compat – Use LectroTest property checks in a Test::Simple world</p> <h2>VERSION</h2>
<p>version 0.5001</p> <h2>SYNOPSIS</h2>
<pre><code>    #!/usr/bin/perl -w
    use MyModule;  # contains code we want to test
    use Test::More tests =&gt; 2;
    use Test::LectroTest::Compat;
    # property specs can now use Test::Builder-based
    # tests such as Test::More's cmp_ok()
    my $prop_nonnegative = Property {
        ##[ x &lt;- Int, y &lt;- Int ]##
        cmp_ok(MyModule::my_function( $x, $y ), '&gt;=', 0);
    }, name =&gt; "my_function output is non-negative" ;
    # and we can now check whether properties hold
    # as a Test::Builder-style test that integrates
    # with other T::B tests
    holds( $prop_nonnegative );   # test whether prop holds
    cmp_ok( 0, '&lt;', 1, "trivial 0&lt;1 test" );  # a "normal" test</code></pre><h2>DESCRIPTION</h2>
<p>This module lets you use mix LectroTest property checking with other popular Test::* modules. With it, you can use &quot;is()&quot;- and &quot;ok()&quot;-style assertions from Test::* modules within your LectroTest property specifications and you can check LectroTest properties as part of a Test::Simple or Test::More test plan. (You can actually take advantage of any module based on Test::Builder, not just Test::Simple and Test::More.)</p>
<p>The module exports a single function &quot;holds&quot; which is described below.</p> <h3>holds(<i>property</i>, <i>opts</i>...)</h3>
<pre>    holds( $prop_nonnegative );  # check prop_nonnegative
    holds( $prop_nonnegative, trials =&gt; 100 );
    holds(
        Property {
            ##[ x &lt;- Int ]##
            my_function2($x) &lt; 0;
        }, name =&gt; &quot;my_function2 is non-positive&quot;
    );
</pre>
<p>Checks whether the given property holds.</p>
<p>When called, this method creates a new Test::LectroTest::TestRunner, asks the TestRunner to check the property, and then reports the result to Test::Builder, which in turn reports to you as part of a typical Test::Simple- or Test::More-style test plan. Any options you provide to &quot;holds&quot; after the property will be passed to the &quot;TestRunner&quot; so you can change the number of trials to run and so on. (See the docs for &quot;new&quot; in Test::LectroTest::TestRunner for the complete list of options.)</p> <h2>TESTING FOR REGRESSIONS AND CORNER CASES</h2>
<p>LectroTest can record failure-causing test cases to a file, and it can play those test cases back as part of its normal testing strategy. The easiest way to take advantage of this feature is to set the <i>regressions</i> parameter when you &quot;use&quot; this module:</p>

<pre>    use Test::LectroTest::Compat
        regressions =&gt; &quot;regressions.txt&quot;;
</pre>
<p>This tells LectroTest to use the file &quot;regressions.txt&quot; for both recording and playing back failures. If you want to record and play back from separate files, or want only to record <i>or</i> play back, use the <i>record_failures</i> and/or <i>playback_failures</i> options:</p>

<pre>    use Test::LectroTest::Compat
        playback_failures =&gt; &quot;regression_suite_for_my_module.txt&quot;,
        record_failures   =&gt; &quot;failures_in_the_field.txt&quot;;
</pre>
<p>See Test::LectroTest::RegressionTesting for more.</p>
<p><b>NOTE:</b> If you pass any of the recording or playback parameters to Test::LectroTest::Compat, you must have version 0.3500 or greater of LectroTest installed. Module authors, update your modules' build dependencies accordingly.</p> <h2>BUGS</h2>
<p>In order to integrate with the Test::Builder testing harness (whose underlying testing model is somewhat incompatible with the needs of random trial-based testing) this module redefines two Test::Builder functions (&quot;ok()&quot; and &quot;diag()&quot;) for the duration of each property check.</p> <h2>SEE ALSO</h2>
<p>For a gentle introduction to LectroTest, see Test::LectroTest::Tutorial. Also, the slides from my LectroTest talk for the Pittsburgh Perl Mongers make for a great introduction. Download a copy from the LectroTest home (see below).</p>
<p>Test::LectroTest::RegressionTesting explains how to test for regressions and corner cases using LectroTest.</p>
<p>Test::LectroTest::Property explains in detail what you can put inside of your property specifications.</p>
<p>Test::LectroTest::Generator describes the many generators and generator combinators that you can use to define the test or condition space that you want LectroTest to search for bugs.</p>
<p>Test::LectroTest::TestRunner describes the objects that check your properties and tells you how to turn their control knobs. You'll want to look here if you're interested in customizing the testing procedure.</p>
<p>Test::Simple and Test::More explain how to do simple case-based testing in Perl.</p>
<p>Test::Builder is the test harness upon which this module is built.</p> <h2>AUTHOR</h2>
<p>Tom Moertel (tom@moertel.com)</p> <h2>INSPIRATION</h2>
<p>The LectroTest project was inspired by Haskell's QuickCheck module by Koen Claessen and John Hughes: http://www.cs.chalmers.se/~rjmh/QuickCheck/.</p> <h2>COPYRIGHT and LICENSE</h2>
<p>Copyright (c) 2004-13 by Thomas G Moertel. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
