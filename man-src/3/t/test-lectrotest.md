---
title: "Test::LectroTest(3)"
name: "test-lectrotest"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-lectrotest/"
description: "Test::LectroTest – Easy, automatic, specification-based tests"
---

<p>Test::LectroTest – Easy, automatic, specification-based tests</p> <h2>VERSION</h2>
<p>version 0.5001</p> <h2>SYNOPSIS</h2>
<pre><code>    #!/usr/bin/perl -w
    use MyModule;  # contains code we want to test
    use Test::LectroTest;
    Property {
        ##[ x &lt;- Int, y &lt;- Int ]##
        MyModule::my_function( $x, $y ) &gt;= 0;
    }, name =&gt; "my_function output is non-negative" ;
    Property { ... }, name =&gt; "yet another property" ;
    # more properties to check here</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a simple (yet full featured) interface to LectroTest, an automated, specification-based testing system for Perl. To use it, declare properties that specify the expected behavior of your software. LectroTest then checks your software to see whether those properties hold.</p>
<p>Declare properties using the &quot;Property&quot; function, which takes a block of code and promotes it to a Test::LectroTest::Property:</p>

<pre>    Property {
        ##[ x &lt;- Int, y &lt;- Int ]##
        MyModule::my_function( $x, $y ) &gt;= 0;
    }, name =&gt; &quot;my_function output is non-negative&quot; ;
</pre>
<p>The first part of the block must contain a generator-binding declaration. For example:</p>

<pre>        ##[  x &lt;- Int, y &lt;- Int  ]##
</pre>
<p>(Note the special bracketing, which is required.) This particular binding says, &quot;For all integers <i>x</i> and <i>y</i>.&quot; (By the way, you aren't limited to integers. LectroTest also gives you booleans, strings, lists, hashes, and more, and it lets you define your own generator types. See Test::LectroTest::Generator for more.)</p>
<p>The second part of the block is simply a snippet of code that makes use of the variables we bound earlier to test whether a property holds for the piece of software we are testing:</p>

<pre>        MyModule::my_function( $x, $y ) &gt;= 0;
</pre>
<p>In this case, it asserts that &quot;MyModule::my_function($x,$y)&quot; returns a non-negative result. (Yes, $x and $y refer to the same <i>x</i> and <i>y</i> that we bound to the generators earlier. LectroTest automagically loads these lexically bound Perl variables with values behind the scenes.)</p>
<p><b>Note:</b> If you want to use testing assertions like &quot;ok&quot; from Test::Simple or &quot;is&quot;, &quot;like&quot;, or &quot;cmp_ok&quot; from Test::More (and the related family of Test::Builder-based testing modules), see Test::LectroTest::Compat, which lets you mix and match LectroTest with these modules.</p>
<p>Finally, we give the whole Property a name, in this case &quot;my_function output is non-negative.&quot; It's a good idea to use a meaningful name because LectroTest refers to properties by name in its output.</p>
<p>Let's take a look at the finished property specification:</p>

<pre>    Property {
        ##[ x &lt;- Int, y &lt;- Int ]##
        MyModule::my_function( $x, $y ) &gt;= 0;
    }, name =&gt; &quot;my_function output is non-negative&quot; ;
</pre>
<p>It says, &quot;For all integers <i>x</i> and <i>y</i>, we assert that my_function's output is non-negative.&quot;</p>
<p>To check whether this property holds, simply put it in a Perl program that uses the Test::LectroTest module. (See the &quot;SYNOPSIS&quot; for an example.) When you run the program, LectroTest will load the property (and any others in the file) and check it by running random trials against the software you're testing.</p>
<p><b>Note:</b> If you want to place LectroTest property checks into a test plan managed by Test::Builder-based modules such as Test::Simple or Test::More, see Test::LectroTest::Compat.</p>
<p>If LectroTest is able to &quot;break&quot; your software during the property check, it will emit a counterexample to your property's assertions and stop. You can plug the counterexample back into your software to debug the problem. (You might also want to add the counterexample to a list of regression tests.)</p>
<p>A successful LectroTest looks like this:</p>

<pre>  1..1
  ok 1 - 'my_function output is non-negative' (1000 attempts)
</pre>
<p>On the other hand, if you're not so lucky:</p>

<pre>  1..1
  not ok 1 - 'my_function output is non-negative' falsified \
      in 324 attempts
  # Counterexample:
  # $x = -34
  # $y = 0
</pre> <h2>EXIT CODE</h2>
<p>The exit code returned by running a suite of property checks is the number of failed checks. The code is 0 if all properties passed their checks or <i>N</i> if <i>N</i> properties failed. (If more than 254 properties failed, the exit code will be 254.)</p> <h2>ADJUSTING THE TESTING PARAMETERS</h2>
<p>There is one testing parameter (among others) that you might wish to change from time to time: the number of trials to run for each property checked. By default it is 1,000. If you want to try more or fewer trials, pass the &quot;trials=&gt;&quot;<i>N</i> flag:</p>

<pre>  use Test::LectroTest trials =&gt; 10_000;
</pre> <h2>TESTING FOR REGRESSIONS AND CORNER CASES</h2>
<p>LectroTest can record failure-causing test cases to a file, and it can play those test cases back as part of its normal testing strategy. The easiest way to take advantage of this feature is to set the <i>regressions</i> parameter when you &quot;use&quot; this module:</p>

<pre>    use Test::LectroTest
        regressions =&gt; &quot;regressions.txt&quot;;
</pre>
<p>This tells LectroTest to use the file &quot;regressions.txt&quot; for both recording and playing back failures. If you want to record and play back from separate files, or want only to record <i>or</i> play back, use the <i>record_failures</i> and/or <i>playback_failures</i> options:</p>

<pre>    use Test::LectroTest
        playback_failures =&gt; &quot;regression_suite_for_my_module.txt&quot;,
        record_failures   =&gt; &quot;failures_in_the_field.txt&quot;;
</pre>
<p>See Test::LectroTest::RegressionTesting for more.</p> <h2>CAVEATS</h2>
<p>When you use this module, it imports all of the generator-building functions from Test::LectroTest::Generator into the your code's namespace. This is almost always what you want, but I figured I ought to say something about it here to reduce the possibility of surprise.</p>
<p>A Property specification must appear in the first column, i.e., without any indentation, in order for it to be automatically loaded and checked. If this poses a problem, let me know, and this restriction can be lifted.</p> <h2>SEE ALSO</h2>
<p>For a gentle introduction to LectroTest, see Test::LectroTest::Tutorial. Also, the slides from my LectroTest talk for the Pittsburgh Perl Mongers make for a great introduction. Download a copy from the LectroTest home (see below).</p>
<p>Test::LectroTest::RegressionTesting explains how to test for regressions and corner cases using LectroTest.</p>
<p>Test::LectroTest::Compat lets you mix LectroTest with the popular family of Test::Builder-based modules such as Test::Simple and Test::More.</p>
<p>Test::LectroTest::Property explains in detail what you can put inside of your property specifications.</p>
<p>Test::LectroTest::Generator describes the many generators and generator combinators that you can use to define the test or condition space that you want LectroTest to search for bugs.</p>
<p>Test::LectroTest::TestRunner describes the objects that check your properties and tells you how to turn their control knobs. You'll want to look here if you're interested in customizing the testing procedure.</p> <h2>LECTROTEST HOME</h2>
<p>The LectroTest home is http://community.moertel.com/LectroTest. There you will find more documentation, presentations, mailing-list archives, a wiki, and other helpful LectroTest-related resources. It's also the best place to ask questions.</p> <h2>AUTHOR</h2>
<p>Tom Moertel (tom@moertel.com)</p> <h2>INSPIRATION</h2>
<p>The LectroTest project was inspired by Haskell's QuickCheck module by Koen Claessen and John Hughes: http://www.cs.chalmers.se/~rjmh/QuickCheck/.</p> <h2>COPYRIGHT and LICENSE</h2>
<p>Copyright (c) 2004-05 by Thomas G Moertel. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
