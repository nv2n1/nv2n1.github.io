---
title: "Test::LectroTest::TestRunner(3)"
name: "test-lectrotest-testrunner"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-lectrotest-testrunner/"
description: "Test::LectroTest::TestRunner – Configurable TAP-compatible engine for running LectroTest property checks"
---

<p>Test::LectroTest::TestRunner – Configurable TAP-compatible engine for running LectroTest property checks</p> <h2>VERSION</h2>
<p>version 0.5001</p> <h2>SYNOPSIS</h2>
<pre><code> use Test::LectroTest::TestRunner;
 my @args = trials =&gt; 1_000, retries =&gt; 20_000;
 my $runner = Test::LectroTest::TestRunner-&gt;new( @args );
 # test a single property and print details upon failure
 my $result = $runner-&gt;run( $a_single_lectrotest_property );
 print $result-&gt;details unless $result-&gt;success;
 # test a suite of properties, w/ Test::Harness::TAP output
 my $num_successful = $runner-&gt;run_suite( @properties );
 print "# All passed!" if $num_successful == @properties;</code></pre><h2>DESCRIPTION</h2>
<p><b>STOP!</b> If you just want to write and run simple tests, see Test::LectroTest. If you really want to learn about the property-checking apparatus or turn its control knobs, read on.</p>
<p>This module provides Test::LectroTest::TestRunner, a class of objects that tests properties by running repeated random trials. Create a TestRunner, configure it, and then call its &quot;run&quot; or &quot;run_suite&quot; methods to test properties individually or in groups.</p> <h2>METHODS</h2>
<p>The following methods are available.</p> <h3>new(<i>named-params</i>)</h3>
<pre>  my $runner = new Test::LectroTest::TestRunner(
    trials      =&gt; 1_000,
    retries     =&gt; 20_000,
    scalefn     =&gt; sub { $_[0] / 2 + 1 },
    verbose     =&gt; 1,
    regressions =&gt; &quot;/path/to/regression_suite.txt&quot;,
  );
</pre>
<p>Creates a new Test::LectroTest::TestRunner and configures it with the given named parameters, if any. Typically, you need only provide the &quot;trials&quot; parameter because the other values are reasonable for almost all situations. Here is what each parameter means:</p>
<dl> 
<dt>trials</dt> 
<dd>The number of trials to run against each property checked. The default is 1_000.</dd> 
<dt>retries</dt> 
<dd>The number of times to allow a property to retry trials (via &quot;$tcon-&gt;retry&quot;) during the entire property check before aborting the check. This is used to prevent infinite looping, should the property retry every attempt.</dd> 
<dt>scalefn</dt> 
<dd>A subroutine that scales the sizing guidance given to input generators. <p>The TestRunner starts with an initial guidance of 1 at the beginning of a property check. For each trial (or retry) of the property, the guidance value is incremented. This causes successive trials to be tried using successively more complex inputs. The &quot;scalefn&quot; subroutine gets to adjust this guidance on the way to the input generators. Typically, you would change the &quot;scalefn&quot; subroutine if you wanted to change the rate and which inputs grow during the course of the trials.</p> </dd> 
<dt>verbose</dt> 
<dd>If this parameter is set to true (the default) the TestRunner will use verbose output that includes things like label frequencies and counterexamples. Otherwise, only one-line summaries will be output. Unless you have a good reason to do otherwise, leave this parameter alone because verbose output is almost always what you want.</dd> 
<dt>record_failures</dt> 
<dd>If this parameter is set to a file's pathname (or a FailureRecorder object), the TestRunner will record property-check failures to the file (or recorder). (This is an easy way to build a regression-testing suite.) If the file cannot be created or written to, this parameter will be ignored. Set this parameter to &quot;undef&quot; (the default) to turn off recording.</dd> 
<dt>playback_failures</dt> 
<dd>If this parameter is set to a file's pathname (or a FailureRecorder object), the TestRunner will load previously recorded failures from the file (or recorder) and use them as <i>additional</i> test cases when checking properties. If the file cannot be read, this option will be ignored. Set this parameter to &quot;undef&quot; (the default) to turn off recording.</dd> 
<dt>regressions</dt> 
<dd>If this parameter is set to a file's pathname (or a FailureRecorder object), the TestRunner will load failures from and record failures to the file (or recorder). Setting this parameter is a shortcut for, and exactly equivalent to, setting <i>record_failures</i> and &lt;playback_failures&gt; to the same value, which is typically what you want when managing a persistent suite of regression tests. <p>This is a write-only accessor.</p> </dd>
</dl>
<p>You can also set and get the values of the configuration properties using accessors of the same name. For example:</p>

<pre>  $runner-&gt;trials( 10_000 );
</pre> <h3>run(<i>property</i>)</h3>
<pre>  $results = $runner-&gt;run( $a_property );
  print $results-&gt;summary, &quot;\n&quot;;
  if ($results-&gt;success) {
      # celebrate!
  }
</pre>
<p>Checks whether the given property holds by running repeated random trials. The result is a Test::LectroTest::TestRunner::results object, which you can query for fined-grained information about the outcome of the check.</p>
<p>The &quot;run&quot; method takes an optional second argument which gives the test number. If it is not provided (usually the case), the next number available from the TestRunner's internal counter is used.</p>

<pre>  $results = $runner-&gt;run( $third_property, 3 );
</pre>
<p>Additionally, if the TestRunner's <i>playback_failures</i> parameter is defined, this method will play back any relevant failure cases from the given playback file (or FailureRecorder).</p>
<p>Additionally, if the TestRunner's <i>record_failures</i> parameter is defined, this method will record any new failures to the given file (or FailureRecorder).</p> <h3>run_suite(<i>properties</i>...)</h3>
<pre>  my $num_successful = $runner-&gt;run_suite( @properties );
  if ($num_successful == @properties) {
      # celebrate most jubilantly!
  }
</pre>
<p>Checks a suite of properties, sending the results of each property checked to &quot;STDOUT&quot; in a form that is compatible with Test::Harness::TAP. For example:</p>

<pre>  1..5
  ok 1 - Property-&gt;new disallows use of 'tcon' in bindings
  ok 2 - magic Property syntax disallows use of 'tcon' in bindings
  ok 3 - exceptions are caught and reported as failures
  ok 4 - pre-flight check catches new w/ no args
  ok 5 - pre-flight check catches unbalanced arguments list
</pre>
<p>By default, labeling statistics and counterexamples (if any) are included in the output if the TestRunner's &quot;verbose&quot; property is true. You may override the default by passing the &quot;verbose&quot; named parameter after all of the properties in the argument list:</p>

<pre>  my $num_successes = $runner-&gt;run_suite( @properties,
                                          verbose =&gt; 1 );
  my $num_failed = @properties - $num_successes;
</pre> <h2>HELPER OBJECTS</h2>
<p>There are two kinds of objects that TestRunner uses as helpers. Neither is meant to be created by you. Rather, a TestRunner will create them on your behalf when they are needed.</p>
<p>The objects are described in the following subsections.</p> <h3>Test::LectroTest::TestRunner::results</h3>
<pre>  my $results = $runner-&gt;run( $a_property );
  print &quot;Property name: &quot;, $results-&gt;name, &quot;: &quot;;
  print $results-&gt;success ? &quot;Winner!&quot; : &quot;Loser!&quot;;
</pre>
<p>This is the object that you get back from &quot;run&quot;. It contains all of the information available about the outcome of a property check and provides the following methods:</p>
<dl> 
<dt>success</dt> 
<dd>Boolean value: True if the property checked out successfully; false otherwise.</dd> 
<dt>summary</dt> 
<dd>Returns a one line summary of the property-check outcome. It does not end with a newline. Example:  <pre>  ok 1 - Property-&gt;new disallows use of 'tcon' in bindings
    </pre> </dd> 
<dt>details</dt> 
<dd>Returns all relevant information about the property-check outcome as a series of lines. The last line is terminated with a newline. The details are identical to the summary (except for the terminating newline) unless label frequencies are present or a counterexample is present, in which case the details will have these extras (the summary does not). Example:  <pre>  1..1
  not ok 1 - 'my_sqrt meets defn of sqrt' falsified in 1 attempts
  # Counterexample:
  # $x = '0.546384454460178';
    </pre> </dd> 
<dt>name</dt> 
<dd>Returns the name of the property to which the results pertain.</dd> 
<dt>number</dt> 
<dd>The number assigned to the property that was checked.</dd> 
<dt>counterexample</dt> 
<dd>Returns the counterexample that &quot;broke&quot; the code being tested, if there is one. Otherwise, returns an empty string. If any notes have been attached to the failing trial, they will be included.</dd> 
<dt>labels</dt> 
<dd>Label counts. If any labels were applied to trials during the property check, this value will be a reference to a hash mapping each combination of labels to the count of trials that had that particular combination. Otherwise, it will be undefined. <p>Note that each trial is counted only once -- for the <i>most-specific</i> combination of labels that was applied to it. For example, consider the following labeling logic:</p>  <pre>  Property {
    ##[ x &lt;- Int ]##
    $tcon-&gt;label(&quot;negative&quot;) if $x &lt; 0;
    $tcon-&gt;label(&quot;odd&quot;)      if $x % 2;
    1;
  }, name =&gt; &quot;negative/odd labeling example&quot;;
    </pre> <p>For a particular trial, if <i>x</i> was 2 (positive and even), the trial would receive no labels. If <i>x</i> was 3 (positive and odd), the trial would be labeled &quot;odd&quot;. If <i>x</i> was -2 (negative and even), the trial would be labeled &quot;negative&quot;. If <i>x</i> was -3 (negative and odd), the trial would be labeled &quot;negative &amp; odd&quot;.</p> </dd> 
<dt>label_frequencies</dt> 
<dd>Returns a string containing a line-by-line accounting of labels applied during the series of trials:  <pre>  print $results-&gt;label_frequencies;
    </pre> <p>The corresponding output looks like this:</p>  <pre>  25% negative
  25% negative &amp; odd
  25% odd
    </pre> <p>If no labels were applied, an empty string is returned.</p> </dd> 
<dt>exception</dt> 
<dd>Returns the text of the exception or error that caused the series of trials to be aborted, if the trials were aborted because an exception or error was intercepted by LectroTest. Otherwise, returns an empty string.</dd> 
<dt>attempts</dt> 
<dd>Returns the count of trials performed.</dd> 
<dt>incomplete</dt> 
<dd>In the event that the series of trials was halted before it was completed (such as when the retry count was exhausted), this method will return the reason. Otherwise, it returns an empty string. <p>Note that a series of trials <i>is</i> complete if a counterexample was found.</p> </dd>
</dl> <h3>Test::LectroTest::TestRunner::testcontroller</h3>
<p>During a live property-check trial, the variable $tcon is available to your Properties. It lets you label the current trial or request that it be re-tried with new inputs.</p>
<p>The following methods are available.</p>
<dl> 
<dt>retry</dt> 
<dd> <pre>    Property {
      ##[ x &lt;- Int ]##
      return $tcon-&gt;retry if $x == 0;
    }, ... ;
    </pre> <p>Stops the current trial and tells the TestRunner to re-try it with new inputs. Typically used to reject a particular case of inputs that doesn't make for a good or valid test. While not required, you will probably want to call &quot;$tcon-&gt;retry&quot; as part of a &quot;return&quot; statement to prevent further execution of your property's logic, the results of which will be thrown out should it run to completion.</p> <p>The return value of &quot;$tcon-&gt;retry&quot; is itself meaningless; it is the side-effect of calling it that causes the current trial to be thrown out and re-tried.</p> </dd> 
<dt>label(<i>string</i>)</dt> 
<dd> <pre>    Property {
      ##[ x &lt;- Int ]##
      $tcon-&gt;label(&quot;negative&quot;) if $x &lt; 0;
      $tcon-&gt;label(&quot;odd&quot;)      if $x % 2;
    }, ... ;
    </pre> <p>Applies a label to the current trial. At the end of the trial, all of the labels are gathered together, and the trial is dropped into a bucket bearing the combined label. See the discussion of &quot;labels&quot; for more.</p> </dd> 
<dt>trivial</dt> 
<dd> <pre>    Property {
      ##[ x &lt;- Int ]##
      $tcon-&gt;trivial if $x == 0;
    }, ... ;
    </pre> <p>Applies the label &quot;trivial&quot; to the current trial. It is identical to calling &quot;label&quot; with &quot;trivial&quot; as the argument.</p> </dd> 
<dt>note(<i>string</i>...)</dt> 
<dd> <pre>    Property {
      ##[ s &lt;- String( charset=&gt;&quot;A-Za-z0-9&quot; ) ]##
      my $s_enc     = encode($s);
      my $s_enc_dec = decode($s_enc);
      $tcon-&gt;note(&quot;s_enc     = $s_enc&quot;,
                  &quot;s_enc_dec = $s_enc_dec&quot;);
      $s eq $s_enc_dec;
    }, name =&gt; &quot;decode is encode's inverse&quot; ;
    </pre> <p>Adds a note (or notes) to the current trial. In the event that the trial fails, these notes will be emitted as part of the counterexample. For example:</p>  <pre>    1..1
    not ok 1 - property 'decode is encode's inverse' \
        falsified in 68 attempts
    #     Counterexample:
    #     $s = &quot;0&quot;;
    #     Notes:
    #     $s_enc     = &quot;&quot;;
    #     $s_enc_dec = &quot;&quot;;
    </pre> <p>Notes can help you debug your code when something goes wrong. Use them as debugging hints to yourself. For example, you can use notes to record the output of each stage of a multi-stage test. That way, if the test fails, you can see what happened in each stage without having to plug the counterexample into your code under a debugger.</p> <p>If you want to include complicated values or data structures in your notes, see the &quot;dump&quot; method, next, which may be more appropriate.</p> </dd> 
<dt>dump(<i>value</i>, <i>name</i>)</dt> 
<dd> <pre>    Property {
      ##[ s &lt;- String ]##
      my $s_enc     = encode($s);
      my $s_enc_dec = decode($s_enc);
      $tcon-&gt;dump($s_enc, &quot;s_enc&quot;);
      $tcon-&gt;dump($s_enc_dec, &quot;s_enc_dec&quot;);
      $s eq $s_enc_dec;
    }, name =&gt; &quot;decode is encode's inverse&quot; ;
    </pre> <p>Adds a note to the current trial in which the given <i>value</i> is dumped. The value will be dumped via Data::Dumper and thus may be complex and contain weird control characters and so on. If you supply a <i>name</i>, it will be used to name the dumped value. Returns <i>value</i> as its result.</p> <p>In the event that the trial fails, the note (and any others) will be emitted as part of the counterexample.</p> <p>See &quot;note&quot; above for more.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Test::LectroTest::Property explains in detail what you can put inside of your property specifications.</p>
<p>Test::LectroTest::RegressionTesting explains how to test for regressions and corner cases using LectroTest.</p>
<p>Test::Harness:TAP documents the Test Anything Protocol, Perl's simple text-based interface between testing modules such as Test::LectroTest and the test harness Test::Harness.</p> <h2>AUTHOR</h2>
<p>Tom Moertel (tom@moertel.com)</p> <h2>INSPIRATION</h2>
<p>The LectroTest project was inspired by Haskell's QuickCheck module by Koen Claessen and John Hughes: http://www.cs.chalmers.se/~rjmh/QuickCheck/.</p> <h2>COPYRIGHT and LICENSE</h2>
<p>Copyright (c) 2004-13 by Thomas G Moertel. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
