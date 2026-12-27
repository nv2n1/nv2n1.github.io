---
title: "Test::Tester(3)"
name: "test-tester"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-tester/"
description: "Test::Tester – Ease testing test modules built with Test::Builder"
---

<p>Test::Tester – Ease testing test modules built with Test::Builder</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::Tester tests =&gt; 6;
  use Test::MyStyle;
  check_test(
    sub {
      is_mystyle_eq("this", "that", "not eq");
    },
    {
      ok =&gt; 0, # expect this to fail
      name =&gt; "not eq",
      diag =&gt; "Expected: 'this'\nGot: 'that'",
    }
  );</code></pre><p>or</p><pre><code>  use Test::Tester tests =&gt; 6;
  use Test::MyStyle;
  check_test(
    sub {
      is_mystyle_qr("this", "that", "not matching");
    },
    {
      ok =&gt; 0, # expect this to fail
      name =&gt; "not matching",
      diag =&gt; qr/Expected: 'this'\s+Got: 'that'/,
    }
  );</code></pre><p>or</p><pre><code>  use Test::Tester;
  use Test::More tests =&gt; 3;
  use Test::MyStyle;
  my ($premature, @results) = run_tests(
    sub {
      is_database_alive("dbname");
    }
  );
  # now use Test::More::like to check the diagnostic output
  like($results[0]-&gt;{diag}, "/^Database ping took \\d+ seconds$"/, "diag");</code></pre><h2>DESCRIPTION</h2>
<p>If you have written a test module based on Test::Builder then Test::Tester allows you to test it with the minimum of effort.</p> <h2>HOW TO USE (THE EASY WAY)</h2>
<p>From version 0.08 Test::Tester no longer requires you to included anything special in your test modules. All you need to do is</p>

<pre>  use Test::Tester;
</pre>
<p>in your test script <b>before</b> any other Test::Builder based modules and away you go.</p>
<p>Other modules based on Test::Builder can be used to help with the testing. In fact you can even use functions from your module to test other functions from the same module (while this is possible it is probably not a good idea, if your module has bugs, then using it to test itself may give the wrong answers).</p>
<p>The easiest way to test is to do something like</p>

<pre>  check_test(
    sub { is_mystyle_eq(&quot;this&quot;, &quot;that&quot;, &quot;not eq&quot;) },
    {
      ok =&gt; 0, # we expect the test to fail
      name =&gt; &quot;not eq&quot;,
      diag =&gt; &quot;Expected: 'this'\nGot: 'that'&quot;,
    }
  );
</pre>
<p>this will execute the is_mystyle_eq test, capturing its results and checking that they are what was expected.</p>
<p>You may need to examine the test results in a more flexible way, for example, the diagnostic output may be quite long or complex or it may involve something that you cannot predict in advance like a timestamp. In this case you can get direct access to the test results:</p>

<pre>  my ($premature, @results) = run_tests(
    sub {
      is_database_alive(&quot;dbname&quot;);
    }
  );
  like($result[0]-&gt;{diag}, &quot;/^Database ping took \\d+ seconds$&quot;/, &quot;diag&quot;);
</pre>
<p>or</p>

<pre>  check_test(
    sub { is_mystyle_qr(&quot;this&quot;, &quot;that&quot;, &quot;not matching&quot;) },
    {
      ok =&gt; 0, # we expect the test to fail
      name =&gt; &quot;not matching&quot;,
      diag =&gt; qr/Expected: 'this'\s+Got: 'that'/,
    }
  );
</pre>
<p>We cannot predict how long the database ping will take so we use Test::More's <b>like()</b> test to check that the diagnostic string is of the right form.</p> <h2>HOW TO USE (THE HARD WAY)</h2>
<p><i>This is here for backwards compatibility only</i></p>
<p>Make your module use the Test::Tester::Capture object instead of the Test::Builder one. How to do this depends on your module but assuming that your module holds the Test::Builder object in $Test and that all your test routines access it through $Test then providing a function something like this</p>

<pre>  sub set_builder
  {
    $Test = shift;
  }
</pre>
<p>should allow your test scripts to do</p>

<pre>  Test::YourModule::set_builder(Test::Tester-&gt;capture);
</pre>
<p>and after that any tests inside your module will captured.</p> <h2>TEST RESULTS</h2>
<p>The result of each test is captured in a hash. These hashes are the same as the hashes returned by Test::Builder-&gt;details but with a couple of extra fields.</p>
<p>These fields are documented in Test::Builder in the <b>details()</b> function</p>
<dl> 
<dt>ok</dt> 
<dd>Did the test pass?</dd> 
<dt>actual_ok</dt> 
<dd>Did the test really pass? That is, did the pass come from Test::Builder-&gt;<b>ok()</b> or did it pass because it was a TODO test?</dd> 
<dt>name</dt> 
<dd>The name supplied for the test.</dd> 
<dt>type</dt> 
<dd>What kind of test? Possibilities include, skip, todo etc. See Test::Builder for more details.</dd> 
<dt>reason</dt> 
<dd>The reason for the skip, todo etc. See Test::Builder for more details.</dd>
</dl>
<p>These fields are exclusive to Test::Tester.</p>
<dl> 
<dt>diag</dt> 
<dd>Any diagnostics that were output for the test. This only includes diagnostics output <b>after</b> the test result is declared. <p>Note that Test::Builder ensures that any diagnostics end in a \n and it in earlier versions of Test::Tester it was essential that you have the final \n in your expected diagnostics. From version 0.10 onward, Test::Tester will add the \n if you forgot it. It will not add a \n if you are expecting no diagnostics. See below for help tracking down hard to find space and tab related problems.</p> </dd> 
<dt>depth</dt> 
<dd>This allows you to check that your test module is setting the correct value for $Test::Builder::Level and thus giving the correct file and line number when a test fails. It is calculated by looking at <b>caller()</b> and $Test::Builder::Level. It should count how many subroutines there are before jumping into the function you are testing. So for example in  <pre>  run_tests( sub { my_test_function(&quot;a&quot;, &quot;b&quot;) } );
    </pre> <p>the depth should be 1 and in</p>  <pre>  sub deeper { my_test_function(&quot;a&quot;, &quot;b&quot;) }
  run_tests(sub { deeper() });
    </pre> <p>depth should be 2, that is 1 for the sub {} and one for <b>deeper()</b>. This might seem a little complex but if your tests look like the simple examples in this doc then you don't need to worry as the depth will always be 1 and that's what Test::Tester expects by default.</p> <p><b>Note</b>: if you do not specify a value for depth in <b>check_test()</b> then it automatically compares it against 1, if you really want to skip the depth test then pass in undef.</p> <p><b>Note</b>: depth will not be correctly calculated for tests that run from a signal handler or an END block or anywhere else that hides the call stack.</p> </dd>
</dl>
<p>Some of Test::Tester's functions return arrays of these hashes, just like Test::Builder-&gt;details. That is, the hash for the first test will be array element 1 (not 0). Element 0 will not be a hash it will be a string which contains any diagnostic output that came before the first test. This should usually be empty, if it's not, it means something output diagnostics before any test results showed up.</p> <h2>SPACES AND TABS</h2>
<p>Appearances can be deceptive, especially when it comes to emptiness. If you are scratching your head trying to work out why Test::Tester is saying that your diagnostics are wrong when they look perfectly right then the answer is probably whitespace. From version 0.10 on, Test::Tester surrounds the expected and got diag values with single quotes to make it easier to spot trailing whitespace. So in this example</p>

<pre>  # Got diag (5 bytes):
  # 'abcd '
  # Expected diag (4 bytes):
  # 'abcd'
</pre>
<p>it is quite clear that there is a space at the end of the first string. Another way to solve this problem is to use colour and inverse video on an ANSI terminal, see below COLOUR below if you want this.</p>
<p>Unfortunately this is sometimes not enough, neither colour nor quotes will help you with problems involving tabs, other non-printing characters and certain kinds of problems inherent in Unicode. To deal with this, you can switch Test::Tester into a mode whereby all &quot;tricky&quot; characters are shown as \{xx}. Tricky characters are those with ASCII code less than 33 or higher than 126. This makes the output more difficult to read but much easier to find subtle differences between strings. To turn on this mode either call show_space() in your test script or set the &quot;TESTTESTERSPACE&quot; environment variable to be a true value. The example above would then look like</p>

<pre>  # Got diag (5 bytes):
  # abcd\x{20}
  # Expected diag (4 bytes):
  # abcd
</pre> <h2>COLOUR</h2>
<p>If you prefer to use colour as a means of finding tricky whitespace characters then you can set the &quot;TESTTESTCOLOUR&quot; environment variable to a comma separated pair of colours, the first for the foreground, the second for the background. For example &quot;white,red&quot; will print white text on a red background. This requires the Term::ANSIColor module. You can specify any colour that would be acceptable to the Term::ANSIColor::color function.</p>
<p>If you spell colour differently, that's no problem. The &quot;TESTTESTERCOLOR&quot; variable also works (if both are set then the British spelling wins out).</p> <h2>EXPORTED FUNCTIONS</h2>
<p><i>($premature, </i><i>@results</i><i>) = run_tests(\&amp;test_sub)</i></p>
<p>\&amp;test_sub is a reference to a subroutine.</p>
<p>run_tests runs the subroutine in $test_sub and captures the results of any tests inside it. You can run more than 1 test inside this subroutine if you like.</p>
<p>$premature is a string containing any diagnostic output from before the first test.</p>
<p>@results is an array of test result hashes.</p>
<p><i>cmp_result(\%result, \%expect, </i><i>$name</i><i>)</i></p>
<p>\%result is a ref to a test result hash.</p>
<p>\%expect is a ref to a hash of expected values for the test result.</p>
<p>cmp_result compares the result with the expected values. If any differences are found it outputs diagnostics. You may leave out any field from the expected result and cmp_result will not do the comparison of that field.</p>
<p><i>cmp_results(\@results, \@expects, </i><i>$name</i><i>)</i></p>
<p>\@results is a ref to an array of test results.</p>
<p>\@expects is a ref to an array of hash refs.</p>
<p>cmp_results checks that the results match the expected results and if any differences are found it outputs diagnostics. It first checks that the number of elements in \@results and \@expects is the same. Then it goes through each result checking it against the expected result as in <b>cmp_result()</b> above.</p>
<p><i>($premature, </i><i>@results</i><i>) = check_tests(\&amp;test_sub, \@expects, </i><i>$name</i><i>)</i></p>
<p>\&amp;test_sub is a reference to a subroutine.</p>
<p>\@expect is a ref to an array of hash refs which are expected test results.</p>
<p>check_tests combines run_tests and cmp_tests into a single call. It also checks if the tests died at any stage.</p>
<p>It returns the same values as run_tests, so you can further examine the test results if you need to.</p>
<p><i>($premature, </i><i>@results</i><i>) = check_test(\&amp;test_sub, \%expect, </i><i>$name</i><i>)</i></p>
<p>\&amp;test_sub is a reference to a subroutine.</p>
<p>\%expect is a ref to an hash of expected values for the test result.</p>
<p>check_test is a wrapper around check_tests. It combines run_tests and cmp_tests into a single call, checking if the test died. It assumes that only a single test is run inside \&amp;test_sub and include a test to make sure this is true.</p>
<p>It returns the same values as run_tests, so you can further examine the test results if you need to.</p>
<p><b><i>show_space()</i></b><i></i></p>
<p>Turn on the escaping of characters as described in the SPACES AND TABS section.</p> <h2>HOW IT WORKS</h2>
<p>Normally, a test module (let's call it Test:MyStyle) calls Test::Builder-&gt;new to get the Test::Builder object. Test::MyStyle calls methods on this object to record information about test results. When Test::Tester is loaded, it replaces Test::Builder's <b>new()</b> method with one which returns a Test::Tester::Delegate object. Most of the time this object behaves as the real Test::Builder object. Any methods that are called are delegated to the real Test::Builder object so everything works perfectly. However once we go into test mode, the method calls are no longer passed to the real Test::Builder object, instead they go to the Test::Tester::Capture object. This object seems exactly like the real Test::Builder object, except, instead of outputting test results and diagnostics, it just records all the information for later analysis.</p> <h2>CAVEATS</h2>
<p>Support for calling Test::Builder-&gt;note is minimal. It's implemented as an empty stub, so modules that use it will not crash but the calls are not recorded for testing purposes like the others. Patches welcome.</p> <h2>SEE ALSO</h2>
<p>Test::Builder the source of testing goodness. Test::Builder::Tester for an alternative approach to the problem tackled by Test::Tester - captures the strings output by Test::Builder. This means you cannot get separate access to the individual pieces of information and you must predict <b>exactly</b> what your test will output.</p> <h2>AUTHOR</h2>
<p>This module is copyright 2005 Fergal Daly &lt;fergal@esatclear.ie&gt;, some parts are based on other people's work.</p>
<p>Plan handling lifted from Test::More. written by Michael G Schwern &lt;schwern@pobox.com&gt;.</p>
<p>Test::Tester::Capture is a cut down and hacked up version of Test::Builder. Test::Builder was written by chromatic &lt;chromatic@wgz.org&gt; and Michael G Schwern &lt;schwern@pobox.com&gt;.</p> <h2>LICENSE</h2>
<p>Under the same license as Perl itself</p>
<p>See &lt;https://dev.perl.org/licenses/&gt;</p>
