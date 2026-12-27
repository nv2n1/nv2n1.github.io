---
title: "Test::Builder(3)"
name: "test-builder"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-builder/"
description: "Test::Builder – Backend for building test libraries"
---

<p>Test::Builder – Backend for building test libraries</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::Test::Module;
  use base 'Test::Builder::Module';
  my $CLASS = __PACKAGE__;
  sub ok {
      my($test, $name) = @_;
      my $tb = $CLASS-&gt;builder;
      $tb-&gt;ok($test, $name);
  }</code></pre><h2>DESCRIPTION</h2>
<p>Test::Simple and Test::More have proven to be popular testing modules, but they're not always flexible enough. Test::Builder provides a building block upon which to write your own test libraries <i>which can</i> <i>work together</i>.</p> <h3>Construction</h3>
<dl> 
<dt><b>new</b></dt> 
<dd> <pre>  my $Test = Test::Builder-&gt;new;
    </pre> <p>Returns a Test::Builder object representing the current state of the test.</p> <p>Since you only run one test per program &quot;new&quot; always returns the same Test::Builder object. No matter how many times you call new(), you're getting the same object. This is called a singleton. This is done so that multiple modules share such global information as the test counter and where test output is going.</p> <p>If you want a completely new Test::Builder object different from the singleton, use &quot;create&quot;.</p> </dd> 
<dt><b>create</b></dt> 
<dd> <pre>  my $Test = Test::Builder-&gt;create;
    </pre> <p>Ok, so there can be more than one Test::Builder object and this is how you get it. You might use this instead of new() if you're testing a Test::Builder based module, but otherwise you probably want &quot;new&quot;.</p> <p><b>NOTE</b>: the implementation is not complete. &quot;level&quot;, for example, is still shared by <b>all</b> Test::Builder objects, even ones created using this method. Also, the method name may change in the future.</p> </dd> 
<dt><b>subtest</b></dt> 
<dd> <pre>    $builder-&gt;subtest($name, \&amp;subtests, @args);
    </pre> <p>See documentation of &quot;subtest&quot; in Test::More.</p> <p>&quot;subtest&quot; also, and optionally, accepts arguments which will be passed to the subtests reference.</p> </dd> 
<dt><b>name</b></dt> 
<dd> <pre> diag $builder-&gt;name;
    </pre> <p>Returns the name of the current builder. Top level builders default to $0 (the name of the executable). Child builders are named via the &quot;child&quot; method. If no name is supplied, will be named &quot;Child of $parent-&gt;name&quot;.</p> </dd> 
<dt><b>reset</b></dt> 
<dd> <pre>  $Test-&gt;reset;
    </pre> <p>Reinitializes the Test::Builder singleton to its original state. Mostly useful for tests run in persistent environments where the same test might be run multiple times in the same process.</p> </dd>
</dl> <h3>Setting up tests</h3>
<p>These methods are for setting up tests and declaring how many there are. You usually only want to call one of these methods.</p>
<dl> 
<dt><b>plan</b></dt> 
<dd> <pre>  $Test-&gt;plan('no_plan');
  $Test-&gt;plan( skip_all =&gt; $reason );
  $Test-&gt;plan( tests =&gt; $num_tests );
    </pre> <p>A convenient way to set up your tests. Call this and Test::Builder will print the appropriate headers and take the appropriate actions.</p> <p>If you call plan(), don't call any of the other methods below.</p> </dd> 
<dt><b>expected_tests</b></dt> 
<dd> <pre>    my $max = $Test-&gt;expected_tests;
    $Test-&gt;expected_tests($max);
    </pre> <p>Gets/sets the number of tests we expect this test to run and prints out the appropriate headers.</p> </dd> 
<dt><b>no_plan</b></dt> 
<dd> <pre>  $Test-&gt;no_plan;
    </pre> <p>Declares that this test will run an indeterminate number of tests.</p> </dd> 
<dt><b>done_testing</b></dt> 
<dd> <pre>  $Test-&gt;done_testing();
  $Test-&gt;done_testing($num_tests);
    </pre> <p>Declares that you are done testing, no more tests will be run after this point.</p> <p>If a plan has not yet been output, it will do so.</p> <p>$num_tests is the number of tests you planned to run. If a numbered plan was already declared, and if this contradicts, a failing test will be run to reflect the planning mistake. If &quot;no_plan&quot; was declared, this will override.</p> <p>If done_testing() is called twice, the second call will issue a failing test.</p> <p>If $num_tests is omitted, the number of tests run will be used, like no_plan.</p> <p>done_testing() is, in effect, used when you'd want to use &quot;no_plan&quot;, but safer. You'd use it like so:</p>  <pre>    $Test-&gt;ok($a == $b);
    $Test-&gt;done_testing();
    </pre> <p>Or to plan a variable number of tests:</p>  <pre>    for my $test (@tests) {
        $Test-&gt;ok($test);
    }
    $Test-&gt;done_testing(scalar @tests);
    </pre> </dd> 
<dt><b>has_plan</b></dt> 
<dd> <pre>  $plan = $Test-&gt;has_plan
    </pre> <p>Find out whether a plan has been defined. $plan is either &quot;undef&quot; (no plan has been set), &quot;no_plan&quot; (indeterminate # of tests) or an integer (the number of expected tests).</p> </dd> 
<dt><b>skip_all</b></dt> 
<dd> <pre>  $Test-&gt;skip_all;
  $Test-&gt;skip_all($reason);
    </pre> <p>Skips all the tests, using the given $reason. Exits immediately with 0.</p> </dd> 
<dt><b>exported_to</b></dt> 
<dd> <pre>  my $pack = $Test-&gt;exported_to;
  $Test-&gt;exported_to($pack);
    </pre> <p>Tells Test::Builder what package you exported your functions to.</p> <p>This method isn't terribly useful since modules which share the same Test::Builder object might get exported to different packages and only the last one will be honored.</p> </dd>
</dl> <h3>Running tests</h3>
<p>These actually run the tests, analogous to the functions in Test::More.</p>
<p>They all return true if the test passed, false if the test failed.</p>
<p>$name is always optional.</p>
<dl> 
<dt><b>ok</b></dt> 
<dd> <pre>  $Test-&gt;ok($test, $name);
    </pre> <p>Your basic test. Pass if $test is true, fail if $test is false. Just like Test::Simple's ok().</p> </dd> 
<dt><b>is_eq</b></dt> 
<dd> <pre>  $Test-&gt;is_eq($got, $expected, $name);
    </pre> <p>Like Test::More's is(). Checks if &quot;$got eq $expected&quot;. This is the string version.</p> <p>&quot;undef&quot; only ever matches another &quot;undef&quot;.</p> </dd> 
<dt><b>is_num</b></dt> 
<dd> <pre>  $Test-&gt;is_num($got, $expected, $name);
    </pre> <p>Like Test::More's is(). Checks if &quot;$got == $expected&quot;. This is the numeric version.</p> <p>&quot;undef&quot; only ever matches another &quot;undef&quot;.</p> </dd> 
<dt><b>isnt_eq</b></dt> 
<dd> <pre>  $Test-&gt;isnt_eq($got, $dont_expect, $name);
    </pre> <p>Like Test::More's isnt(). Checks if &quot;$got ne $dont_expect&quot;. This is the string version.</p> </dd> 
<dt><b>isnt_num</b></dt> 
<dd> <pre>  $Test-&gt;isnt_num($got, $dont_expect, $name);
    </pre> <p>Like Test::More's isnt(). Checks if &quot;$got ne $dont_expect&quot;. This is the numeric version.</p> </dd> 
<dt><b>like</b></dt> 
<dd> <pre>  $Test-&gt;like($thing, qr/$regex/, $name);
  $Test-&gt;like($thing, '/$regex/', $name);
    </pre> <p>Like Test::More's like(). Checks if $thing matches the given $regex.</p> </dd> 
<dt><b>unlike</b></dt> 
<dd> <pre>  $Test-&gt;unlike($thing, qr/$regex/, $name);
  $Test-&gt;unlike($thing, '/$regex/', $name);
    </pre> <p>Like Test::More's unlike(). Checks if $thing <b>does not match</b> the given $regex.</p> </dd> 
<dt><b>cmp_ok</b></dt> 
<dd> <pre>  $Test-&gt;cmp_ok($thing, $type, $that, $name);
    </pre> <p>Works just like Test::More's cmp_ok().</p>  <pre>    $Test-&gt;cmp_ok($big_num, '!=', $other_big_num);
    </pre> </dd>
</dl> <h3>Other Testing Methods</h3>
<p>These are methods which are used in the course of writing a test but are not themselves tests.</p>
<dl> 
<dt><b>BAIL_OUT</b></dt> 
<dd> <pre>    $Test-&gt;BAIL_OUT($reason);
    </pre> <p>Indicates to the Test::Harness that things are going so badly all testing should terminate. This includes running any additional test scripts.</p> <p>It will exit with 255.</p> </dd> 
<dt><b>skip</b></dt> 
<dd> <pre>    $Test-&gt;skip;
    $Test-&gt;skip($why);
    </pre> <p>Skips the current test, reporting $why.</p> </dd> 
<dt><b>todo_skip</b></dt> 
<dd> <pre>  $Test-&gt;todo_skip;
  $Test-&gt;todo_skip($why);
    </pre> <p>Like skip(), only it will declare the test as failing and TODO. Similar to</p>  <pre>    print &quot;not ok $tnum # TODO $why\n&quot;;
    </pre> </dd>
</dl> <h3>Test building utility methods</h3>
<p>These methods are useful when writing your own test methods.</p>
<dl> 
<dt><b>maybe_regex</b></dt> 
<dd> <pre>  $Test-&gt;maybe_regex(qr/$regex/);
  $Test-&gt;maybe_regex('/$regex/');
    </pre> <p>This method used to be useful back when Test::Builder worked on Perls before 5.6 which didn't have qr//. Now its pretty useless.</p> <p>Convenience method for building testing functions that take regular expressions as arguments.</p> <p>Takes a quoted regular expression produced by &quot;qr//&quot;, or a string representing a regular expression.</p> <p>Returns a Perl value which may be used instead of the corresponding regular expression, or &quot;undef&quot; if its argument is not recognized.</p> <p>For example, a version of like(), sans the useful diagnostic messages, could be written as:</p>  <pre>  sub laconic_like {
      my ($self, $thing, $regex, $name) = @_;
      my $usable_regex = $self-&gt;maybe_regex($regex);
      die &quot;expecting regex, found '$regex'\n&quot;
          unless $usable_regex;
      $self-&gt;ok($thing =~ m/$usable_regex/, $name);
  }
    </pre> </dd> 
<dt><b>is_fh</b></dt> 
<dd> <pre>    my $is_fh = $Test-&gt;is_fh($thing);
    </pre> <p>Determines if the given $thing can be used as a filehandle.</p> </dd>
</dl> <h3>Test style</h3>
<dl> 
<dt><b>level</b></dt> 
<dd> <pre>    $Test-&gt;level($how_high);
    </pre> <p>How far up the call stack should $Test look when reporting where the test failed.</p> <p>Defaults to 1.</p> <p>Setting $Test::Builder::Level overrides. This is typically useful localized:</p>  <pre>    sub my_ok {
        my $test = shift;
        local $Test::Builder::Level = $Test::Builder::Level + 1;
        $TB-&gt;ok($test);
    }
    </pre> <p>To be polite to other functions wrapping your own you usually want to increment $Level rather than set it to a constant.</p> </dd> 
<dt><b>use_numbers</b></dt> 
<dd> <pre>    $Test-&gt;use_numbers($on_or_off);
    </pre> <p>Whether or not the test should output numbers. That is, this if true:</p>  <pre>  ok 1
  ok 2
  ok 3
    </pre> <p>or this if false</p>  <pre>  ok
  ok
  ok
    </pre> <p>Most useful when you can't depend on the test output order, such as when threads or forking is involved.</p> <p>Defaults to on.</p> </dd> 
<dt><b>no_diag</b></dt> 
<dd> <pre>    $Test-&gt;no_diag($no_diag);
    </pre> <p>If set true no diagnostics will be printed. This includes calls to diag().</p> </dd> 
<dt><b>no_ending</b></dt> 
<dd> <pre>    $Test-&gt;no_ending($no_ending);
    </pre> <p>Normally, Test::Builder does some extra diagnostics when the test ends. It also changes the exit code as described below.</p> <p>If this is true, none of that will be done.</p> </dd> 
<dt><b>no_header</b></dt> 
<dd> <pre>    $Test-&gt;no_header($no_header);
    </pre> <p>If set to true, no &quot;1..N&quot; header will be printed.</p> </dd>
</dl> <h3>Output</h3>
<p>Controlling where the test output goes.</p>
<p>It's ok for your test to change where STDOUT and STDERR point to, Test::Builder's default output settings will not be affected.</p>
<dl> 
<dt><b>diag</b></dt> 
<dd> <pre>    $Test-&gt;diag(@msgs);
    </pre> <p>Prints out the given @msgs. Like &quot;print&quot;, arguments are simply appended together.</p> <p>Normally, it uses the failure_output() handle, but if this is for a TODO test, the todo_output() handle is used.</p> <p>Output will be indented and marked with a # so as not to interfere with test output. A newline will be put on the end if there isn't one already.</p> <p>We encourage using this rather than calling print directly.</p> <p>Returns false. Why? Because diag() is often used in conjunction with a failing test (&quot;ok() || diag()&quot;) it &quot;passes through&quot; the failure.</p>  <pre>    return ok(...) || diag(...);
    </pre> </dd> 
<dt><b>note</b></dt> 
<dd> <pre>    $Test-&gt;note(@msgs);
    </pre> <p>Like diag(), but it prints to the output() handle so it will not normally be seen by the user except in verbose mode.</p> </dd> 
<dt><b>explain</b></dt> 
<dd> <pre>    my @dump = $Test-&gt;explain(@msgs);
    </pre> <p>Will dump the contents of any references in a human readable format. Handy for things like...</p>  <pre>    is_deeply($have, $want) || diag explain $have;
    </pre> <p>or</p>  <pre>    is_deeply($have, $want) || note explain $have;
    </pre> </dd> 
<dt><b>output</b></dt> 
 
<dt><b>failure_output</b></dt> 
 
<dt><b>todo_output</b></dt> 
<dd> <pre>    my $filehandle = $Test-&gt;output;
    $Test-&gt;output($filehandle);
    $Test-&gt;output($filename);
    $Test-&gt;output(\$scalar);
    </pre> <p>These methods control where Test::Builder will print its output. They take either an open $filehandle, a $filename to open and write to or a $scalar reference to append to. It will always return a $filehandle.</p> <p><b>output</b> is where normal &quot;ok/not ok&quot; test output goes.</p> <p>Defaults to STDOUT.</p> <p><b>failure_output</b> is where diagnostic output on test failures and diag() goes. It is normally not read by Test::Harness and instead is displayed to the user.</p> <p>Defaults to STDERR.</p> <p>&quot;todo_output&quot; is used instead of failure_output() for the diagnostics of a failing TODO test. These will not be seen by the user.</p> <p>Defaults to STDOUT.</p> </dd> 
<dt>reset_outputs</dt> 
<dd> <pre>  $tb-&gt;reset_outputs;
    </pre> <p>Resets all the output filehandles back to their defaults.</p> </dd> 
<dt>carp</dt> 
<dd> <pre>  $tb-&gt;carp(@message);
    </pre> <p>Warns with @message but the message will appear to come from the point where the original test function was called (&quot;$tb-&gt;caller&quot;).</p> </dd> 
<dt>croak</dt> 
<dd> <pre>  $tb-&gt;croak(@message);
    </pre> <p>Dies with @message but the message will appear to come from the point where the original test function was called (&quot;$tb-&gt;caller&quot;).</p> </dd>
</dl> <h3>Test Status and Info</h3>
<dl> 
<dt><b>no_log_results</b></dt> 
<dd>This will turn off result long-term storage. Calling this method will make &quot;details&quot; and &quot;summary&quot; useless. You may want to use this if you are running enough tests to fill up all available memory.  <pre>    Test::Builder-&gt;new-&gt;no_log_results();
    </pre> <p>There is no way to turn it back on.</p> </dd> 
<dt><b>current_test</b></dt> 
<dd> <pre>    my $curr_test = $Test-&gt;current_test;
    $Test-&gt;current_test($num);
    </pre> <p>Gets/sets the current test number we're on. You usually shouldn't have to set this.</p> <p>If set forward, the details of the missing tests are filled in as 'unknown'. if set backward, the details of the intervening tests are deleted. You can erase history if you really want to.</p> </dd> 
<dt><b>is_passing</b></dt> 
<dd> <pre>   my $ok = $builder-&gt;is_passing;
    </pre> <p>Indicates if the test suite is currently passing.</p> <p>More formally, it will be false if anything has happened which makes it impossible for the test suite to pass. True otherwise.</p> <p>For example, if no tests have run is_passing() will be true because even though a suite with no tests is a failure you can add a passing test to it and start passing.</p> <p>Don't think about it too much.</p> </dd> 
<dt><b>summary</b></dt> 
<dd> <pre>    my @tests = $Test-&gt;summary;
    </pre> <p>A simple summary of the tests so far. True for pass, false for fail. This is a logical pass/fail, so todos are passes.</p> <p>Of course, test #1 is $tests[0], etc...</p> </dd> 
<dt><b>details</b></dt> 
<dd> <pre>    my @tests = $Test-&gt;details;
    </pre> <p>Like summary(), but with a lot more detail.</p>  <pre>    $tests[$test_num - 1] =
            { 'ok'       =&gt; is the test considered a pass?
              actual_ok  =&gt; did it literally say 'ok'?
              name       =&gt; name of the test (if any)
              type       =&gt; type of test (if any, see below).
              reason     =&gt; reason for the above (if any)
            };
    </pre> <p>'ok' is true if Test::Harness will consider the test to be a pass.</p> <p>'actual_ok' is a reflection of whether or not the test literally printed 'ok' or 'not ok'. This is for examining the result of 'todo' tests.</p> <p>'name' is the name of the test.</p> <p>'type' indicates if it was a special test. Normal tests have a type of ''. Type can be one of the following:</p>  <pre>    skip        see skip()
    todo        see todo()
    todo_skip   see todo_skip()
    unknown     see below
    </pre> <p>Sometimes the Test::Builder test counter is incremented without it printing any test output, for example, when current_test() is changed. In these cases, Test::Builder doesn't know the result of the test, so its type is 'unknown'. These details for these tests are filled in. They are considered ok, but the name and actual_ok is left &quot;undef&quot;.</p> <p>For example &quot;not ok 23 - hole count # TODO insufficient donuts&quot; would result in this structure:</p>  <pre>    $tests[22] =    # 23 - 1, since arrays start from 0.
      { ok        =&gt; 1,   # logically, the test passed since its todo
        actual_ok =&gt; 0,   # in absolute terms, it failed
        name      =&gt; 'hole count',
        type      =&gt; 'todo',
        reason    =&gt; 'insufficient donuts'
      };
    </pre> </dd> 
<dt><b>todo</b></dt> 
<dd> <pre>    my $todo_reason = $Test-&gt;todo;
    my $todo_reason = $Test-&gt;todo($pack);
    </pre> <p>If the current tests are considered &quot;TODO&quot; it will return the reason, if any. This reason can come from a $TODO variable or the last call to todo_start().</p> <p>Since a TODO test does not need a reason, this function can return an empty string even when inside a TODO block. Use &quot;$Test-&gt;in_todo&quot; to determine if you are currently inside a TODO block.</p> <p>todo() is about finding the right package to look for $TODO in. It's pretty good at guessing the right package to look at. It first looks for the caller based on &quot;$Level + 1&quot;, since todo() is usually called inside a test function. As a last resort it will use exported_to().</p> <p>Sometimes there is some confusion about where todo() should be looking for the $TODO variable. If you want to be sure, tell it explicitly what $pack to use.</p> </dd> 
<dt><b>find_TODO</b></dt> 
<dd> <pre>    my $todo_reason = $Test-&gt;find_TODO();
    my $todo_reason = $Test-&gt;find_TODO($pack);
    </pre> <p>Like todo() but only returns the value of $TODO ignoring todo_start().</p> <p>Can also be used to set $TODO to a new value while returning the old value:</p>  <pre>    my $old_reason = $Test-&gt;find_TODO($pack, 1, $new_reason);
    </pre> </dd> 
<dt><b>in_todo</b></dt> 
<dd> <pre>    my $in_todo = $Test-&gt;in_todo;
    </pre> <p>Returns true if the test is currently inside a TODO block.</p> </dd> 
<dt><b>todo_start</b></dt> 
<dd> <pre>    $Test-&gt;todo_start();
    $Test-&gt;todo_start($message);
    </pre> <p>This method allows you declare all subsequent tests as TODO tests, up until the &quot;todo_end&quot; method has been called.</p> <p>The &quot;TODO:&quot; and $TODO syntax is generally pretty good about figuring out whether or not we're in a TODO test. However, often we find that this is not possible to determine (such as when we want to use $TODO but the tests are being executed in other packages which can't be inferred beforehand).</p> <p>Note that you can use this to nest &quot;todo&quot; tests</p>  <pre> $Test-&gt;todo_start('working on this');
 # lots of code
 $Test-&gt;todo_start('working on that');
 # more code
 $Test-&gt;todo_end;
 $Test-&gt;todo_end;
    </pre> <p>This is generally not recommended, but large testing systems often have weird internal needs.</p> <p>We've tried to make this also work with the TODO: syntax, but it's not guaranteed and its use is also discouraged:</p>  <pre> TODO: {
     local $TODO = 'We have work to do!';
     $Test-&gt;todo_start('working on this');
     # lots of code
     $Test-&gt;todo_start('working on that');
     # more code
     $Test-&gt;todo_end;
     $Test-&gt;todo_end;
 }
    </pre> <p>Pick one style or another of &quot;TODO&quot; to be on the safe side.</p> </dd> 
<dt>&quot;todo_end&quot;</dt> 
<dd> <pre> $Test-&gt;todo_end;
    </pre> <p>Stops running tests as &quot;TODO&quot; tests. This method is fatal if called without a preceding &quot;todo_start&quot; method call.</p> </dd> 
<dt><b>caller</b></dt> 
<dd> <pre>    my $package = $Test-&gt;caller;
    my($pack, $file, $line) = $Test-&gt;caller;
    my($pack, $file, $line) = $Test-&gt;caller($height);
    </pre> <p>Like the normal caller(), except it reports according to your level().</p> <p>$height will be added to the level().</p> <p>If caller() winds up off the top of the stack it report the highest context.</p> </dd>
</dl> <h2>EXIT CODES</h2>
<p>If all your tests passed, Test::Builder will exit with zero (which is normal). If anything failed it will exit with how many failed. If you run less (or more) tests than you planned, the missing (or extras) will be considered failures. If no tests were ever run Test::Builder will throw a warning and exit with 255. If the test died, even after having successfully completed all its tests, it will still be considered a failure and will exit with 255.</p>
<p>So the exit codes are...</p>

<pre>    0                   all tests successful
    255                 test died or all passed but wrong # of tests run
    any other number    how many failed (including missing or extras)
</pre>
<p>If you fail more than 254 tests, it will be reported as 254.</p> <h2>THREADS</h2>
<p>In perl 5.8.1 and later, Test::Builder is thread-safe. The test number is shared by all threads. This means if one thread sets the test number using current_test() they will all be affected.</p>
<p>While versions earlier than 5.8.1 had threads they contain too many bugs to support.</p>
<p>Test::Builder is only thread-aware if threads.pm is loaded <i>before</i> Test::Builder.</p>
<p>You can directly disable thread support with one of the following:</p>

<pre>    $ENV{T2_NO_IPC} = 1
</pre>
<p>or</p>

<pre>    no Test2::IPC;
</pre>
<p>or</p>

<pre>    Test2::API::test2_ipc_disable()
</pre> <h2>MEMORY</h2>
<p>An informative hash, accessible via details(), is stored for each test you perform. So memory usage will scale linearly with each test run. Although this is not a problem for most test suites, it can become an issue if you do large (hundred thousands to million) combinatorics tests in the same run.</p>
<p>In such cases, you are advised to either split the test file into smaller ones, or use a reverse approach, doing &quot;normal&quot; (code) compares and triggering fail() should anything go unexpected.</p>
<p>Future versions of Test::Builder will have a way to turn history off.</p> <h2>EXAMPLES</h2>
<p>CPAN can provide the best examples. Test::Simple, Test::More, Test::Exception and Test::Differences all use Test::Builder.</p> <h2>SEE ALSO</h2> <h3>INTERNALS</h3>
<p>Test2, Test2::API</p> <h3>LEGACY</h3>
<p>Test::Simple, Test::More</p> <h3>EXTERNAL</h3>
<p>Test::Harness</p> <h2>AUTHORS</h2>
<p>Original code by chromatic, maintained by Michael G Schwern &lt;schwern@pobox.com&gt;</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2002-2008 by chromatic &lt;chromatic@wgz.org&gt; and <br/> Michael G Schwern &lt;schwern@pobox.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;https://dev.perl.org/licenses/&gt;</p>
