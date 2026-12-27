---
title: "TAP::Parser::Result::Test(3)"
name: "tap-parser-result-test"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tap-parser-result-test/"
description: "TAP::Parser::Result::Test – Test result token."
---

<p>TAP::Parser::Result::Test – Test result token.</p> <h2>VERSION</h2>
<p>Version 3.50</p> <h2>DESCRIPTION</h2>
<p>This is a subclass of TAP::Parser::Result. A token of this class will be returned if a test line is encountered.</p>

<pre> 1..1
 ok 1 - woo hooo!
</pre> <h2>OVERRIDDEN METHODS</h2>
<p>This class is the workhorse of the TAP::Parser system. Most TAP lines will be test lines and if &quot;$result-&gt;is_test&quot;, then you have a bunch of methods at your disposal.</p> <h3>Instance Methods</h3>
<p><i>&quot;ok&quot;</i><i></i></p>

<pre>  my $ok = $result-&gt;ok;
</pre>
<p>Returns the literal text of the &quot;ok&quot; or &quot;not ok&quot; status.</p>
<p><i>&quot;number&quot;</i><i></i></p>

<pre>  my $test_number = $result-&gt;number;
</pre>
<p>Returns the number of the test, even if the original TAP output did not supply that number.</p>
<p><i>&quot;description&quot;</i><i></i></p>

<pre>  my $description = $result-&gt;description;
</pre>
<p>Returns the description of the test, if any. This is the portion after the test number but before the directive.</p>
<p><i>&quot;directive&quot;</i><i></i></p>

<pre>  my $directive = $result-&gt;directive;
</pre>
<p>Returns either &quot;TODO&quot; or &quot;SKIP&quot; if either directive was present for a test line.</p>
<p><i>&quot;explanation&quot;</i><i></i></p>

<pre>  my $explanation = $result-&gt;explanation;
</pre>
<p>If a test had either a &quot;TODO&quot; or &quot;SKIP&quot; directive, this method will return the accompanying explanation, if present.</p>

<pre>  not ok 17 - 'Pigs can fly' # TODO not enough acid
</pre>
<p>For the above line, the explanation is <i>not enough acid</i>.</p>
<p><i>&quot;is_ok&quot;</i><i></i></p>

<pre>  if ( $result-&gt;is_ok ) { ... }
</pre>
<p>Returns a boolean value indicating whether or not the test passed. Remember that for TODO tests, the test always passes.</p>
<p>If the test is unplanned, this method will always return false. See &quot;is_unplanned&quot;.</p>
<p><i>&quot;is_actual_ok&quot;</i><i></i></p>

<pre>  if ( $result-&gt;is_actual_ok ) { ... }
</pre>
<p>Returns a boolean value indicating whether or not the test passed, regardless of its TODO status.</p>
<p><i>&quot;actual_passed&quot;</i><i></i></p>
<p>Deprecated. Please use &quot;is_actual_ok&quot; instead.</p>
<p><i>&quot;todo_passed&quot;</i><i></i></p>

<pre>  if ( $test-&gt;todo_passed ) {
     # test unexpectedly succeeded
  }
</pre>
<p>If this is a TODO test and an 'ok' line, this method returns true. Otherwise, it will always return false (regardless of passing status on non-todo tests).</p>
<p>This is used to track which tests unexpectedly succeeded.</p>
<p><i>&quot;todo_failed&quot;</i><i></i></p>

<pre>  # deprecated in favor of 'todo_passed'.  This method was horribly misnamed.
</pre>
<p>This was a badly misnamed method. It indicates which TODO tests unexpectedly succeeded. Will now issue a warning and call &quot;todo_passed&quot;.</p>
<p><i>&quot;has_skip&quot;</i><i></i></p>

<pre>  if ( $result-&gt;has_skip ) { ... }
</pre>
<p>Returns a boolean value indicating whether or not this test has a SKIP directive.</p>
<p><i>&quot;has_todo&quot;</i><i></i></p>

<pre>  if ( $result-&gt;has_todo ) { ... }
</pre>
<p>Returns a boolean value indicating whether or not this test has a TODO directive.</p>
<p><i>&quot;as_string&quot;</i><i></i></p>

<pre>  print $result-&gt;as_string;
</pre>
<p>This method prints the test as a string. It will probably be similar, but not necessarily identical, to the original test line. Directives are capitalized, some whitespace may be trimmed and a test number will be added if it was not present in the original line. If you need the original text of the test line, use the &quot;raw&quot; method.</p>
<p><i>&quot;is_unplanned&quot;</i><i></i></p>

<pre>  if ( $test-&gt;is_unplanned ) { ... }
  $test-&gt;is_unplanned(1);
</pre>
<p>If a test number is greater than the number of planned tests, this method will return true. Unplanned tests will <i>always</i> return false for &quot;is_ok&quot;, regardless of whether or not the test &quot;has_todo&quot;.</p>
<p>Note that if tests have a trailing plan, it is not possible to set this property for unplanned tests as we do not know it's unplanned until the plan is reached:</p>

<pre>  print &lt;&lt;'END';
  ok 1
  ok 2
  1..1
  END
</pre>
