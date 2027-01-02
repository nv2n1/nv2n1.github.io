---
title: "Test::LectroTest::Property(3)"
name: "test-lectrotest-property"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-lectrotest-property/"
description: "Test::LectroTest::Property – Properties that make testable claims about your software"
---

<p>Test::LectroTest::Property – Properties that make testable claims about your software</p> <h2>VERSION</h2>
<p>version 0.5001</p> <h2>SYNOPSIS</h2>
<pre><code> use MyModule;  # provides my_function_to_test
 use Test::LectroTest::Generator qw( :common );
 use Test::LectroTest::Property qw( Test );
 use Test::LectroTest::TestRunner;
 my $prop_non_neg = Property {
     ##[ x &lt;- Int, y &lt;- Int ]##
     $tcon-&gt;label("negative") if $x &lt; 0;
     $tcon-&gt;label("odd")      if $x % 2;
     $tcon-&gt;retry             if $y == 0;  # 0 can't be used in test
     my_function_to_test( $x, $y ) &gt;= 0;
 }, name =&gt; "my_function_to_test output is non-negative";
 my $runner = Test::LectroTest::TestRunner-&gt;new();
 $runner-&gt;run_suite(
     $prop_non_neg,
     # ... more properties here ...
 );</code></pre><h2>DESCRIPTION</h2>
<p><b>STOP!</b> If you're just looking for an easy way to write and run unit tests, see Test::LectroTest first. Once you're comfortable with what is presented there and ready to delve into the full offerings of properties, this is the document for you.</p>
<p>This module allows you to define Properties that can be checked automatically by Test::LectroTest. A Property is a specification of your software's required behavior over a given set of conditions. The set of conditions is given by a generator-binding specification. The required behavior is defined implicitly by a block of code that tests your software for a given set of generated conditions; if your software matches the expected behavor, the block of code returns true; otherwise, false.</p>
<p>This documentation serves as reference documentation for LectroTest Properties. If you don't understand the basics of Properties yet, see &quot;OVERVIEW&quot; in Test::LectroTest::Tutorial before continuing.</p> <h3>Two ways to create Properties</h3>
<p>There are two ways to create a property:</p>
<dl> 
<dt>1.</dt> 
<dd>Use the &quot;Property&quot; function to promote a block of code that contains both a generator-binding specification and a behavior test into a Test::LectroTest::Property object. <b>This is the preferred method.</b> Example:  <pre>  my $prop1 = Property {
      ##[ x &lt;- Int ]##
      thing_to_test($x) &gt;= 0;
  }, name =&gt; &quot;thing_to_test is non-negative&quot;;
    </pre> </dd> 
<dt>2.</dt> 
<dd>Use the &quot;new&quot; method of Test::LectroTest::Property and provide it with the necessary ingredients via named parameters:  <pre>  my $prop2 = Test::LectroTest::Property-&gt;new(
      inputs =&gt; [ x =&gt; Int ],
      test   =&gt; sub { my ($tcon,$x) = @_;
                      thing_to_test($x) &gt;= 0 },
      name   =&gt; &quot;thing_to_test is non-negative&quot;
  );
    </pre> </dd>
</dl>
<p>Both are equivalent, but the first is concise, easier to read, and lets LectroTest do some of the heavy lifting for you. The second is probably better, however, if you are constructing property specifications programmatically.</p> <h3>Generator-binding specification</h3>
<p>The generator-binding specification declares that certain variables are to be bound to certain kinds of random-value generators during the tests of your software's behavior. The number and kind of generators define the &quot;condition space&quot; that is examined during property checks.</p>
<p>If you use the &quot;Property&quot; function to create your properties, your generator-binding specification must come first in your code block, and you must use the following syntax:</p>

<pre>  ##[ var1 &lt;- gen1, var2 &lt;- gen2, ... ]##
</pre>
<p>Comments are not allowed within the specification, but you may break it across multiple lines:</p>

<pre>  ##[ var1 &lt;- gen1,
      var2 &lt;- gen2, ...
  ]##
</pre>
<p>or</p>

<pre>  ##[
      var1 &lt;- gen1,
      var2 &lt;- gen2, ...
  ]##
</pre>
<p>Further, for better integration with syntax-highlighting IDEs, the terminating &quot;]##&quot; delimiter may be preceded by a hash symbol &quot;#&quot; and optional whitespace to make it appear like a comment:</p>

<pre>  ##[
      var1 &lt;- gen1,
      var2 &lt;- gen2, ...
  # ]##
</pre>
<p>On the other hand, if you use &quot;Test::LectroTest::Property-&gt;new()&quot; to create your objects, the generator-binding specification takes the form of an array reference containing variable-generator pairs that is passed to &quot;new()&quot; via the parameter named &quot;inputs&quot;:</p>

<pre>  inputs =&gt; [ var1 =&gt; gen1, var2 =&gt; gen2, ... ]
</pre>
<p>Normal Perl syntax applies here.</p> <h3>Specifying multiple sets of generator bindings</h3>
<p>Sometimes you may want to repeat a property check with multiple sets of generator bindings. This can happen, for instance, when your condition space is vast and you want to ensure that a particular portion of it receives focused coverage while still sampling the overall space. For times like this, you can list multiple sets of bindings within the &quot;##[&quot; and &quot;]##&quot; delimiters, like so:</p>

<pre>  ##[ var1 &lt;- gen1A, ... ],
    [ var1 &lt;- gen1B, ... ],
    ... more sets of bindings ...
    [ var1 &lt;- gen1N, ... ]##
</pre>
<p>Note that only the first and last set need the special delimiters.</p>
<p>The equivalent when using &quot;new()&quot; is as follows:</p>

<pre>  inputs =&gt; [ [ var1 =&gt; gen1A, ... ],
              [ var1 =&gt; gen1B, ... ],
              ...
              [ var1 =&gt; gen1N, ... ] ]
</pre>
<p>Regardless of how you declare the sets of bindings, each set must provide bindings for the exact same set of variables. (The generators, of course, can be different.) For example, this kind of thing is illegal:</p>

<pre>  ##[ x &lt;- Int ], [ y &lt;- Int ]##
</pre>
<p>The above is illegal because both sets of bindings must use <i>x</i> or both must use <i>y</i>; they can't each use a different variable.</p>

<pre>  ##[ x &lt;- Int             ],
    [ x &lt;- Int, y &lt;- Float ]##
</pre>
<p>The above is illegal because the second set has an extra variable that isn't present in the first. Both sets must use exactly the same variables. None of the variables may be extra, none may be missing, and all must be named identically across the sets of bindings.</p> <h3>Behavior test</h3>
<p>The behavior test is a subroutine that accepts a test-controller object and a given set of input conditions, tests your software's observed behavior against the required behavior with respect to the input conditions, and returns true or false to indicate acceptance or rejection. If you are using the &quot;Property&quot; function to create your property objects, lexically bound variables are created and loaded with values automatically, per your input-generator specification, so you can just go ahead and use the variables immediately:</p>

<pre>  my $prop = Property {
    ##[ i &lt;- Int, delta &lt;- Float(range=&gt;[0,1]) ]##
    my $lo_val = my_thing_to_test($i);
    my $hi_val = my_thing_to_test($i + $delta);
    $lo_val == $hi_val;
  }, name =&gt; &quot;my_thing_to_test ignores fractions&quot; ;
</pre>
<p>On the other hand, if you are using &quot;Test::LectroTest::Property-&gt;new()&quot;, you must declare and initialize these variables manually from Perl's @_ variable <i>in</i> <i>lexicographically increasing order</i> after receiving $tcon, the test controller object. (This inconvenience, by the way, is why the former method is preferred.) The hard way:</p>

<pre>  my $prop = Test::LectroTest::Property-&gt;new(
    inputs =&gt; [ i =&gt; Int, delta =&gt; Float(range=&gt;[0,1]) ],
    test =&gt; sub {
        my ($tcon, $delta, $i) = @_;
        my $lo_val = my_thing_to_test($i);
        my $hi_val = my_thing_to_test($i + $delta);
        $lo_val == $hi_val
    },
    name =&gt; &quot;my_thing_to_test ignores fractions&quot;
  ) ;
</pre> <h3>Control logic, retries, and labeling</h3>
<p>Inside the behavior test, you have access to a special variable $tcon that allows you to interact with the test controller. Through $tcon you can do the following:</p>
<ul> <li>retry the current trial with different inputs (if you don't like the inputs you were given at first)</li> <li>add labels to the current trial for reporting purposes</li> <li>attach notes and variable dumps to the current trial for diagnostic purposes, should the trial fail</li>
</ul>
<p>(For the full details of what you can do with $tcon see the &quot;testcontroller&quot; section of Test::LectroTest::TestRunner.)</p>
<p>For example, let's say that we have written a function &quot;my_sqrt&quot; that returns the square root of its input. In order to check whether our implementation fulfills the mathematical definition of square root, we might specify the following property:</p>

<pre>  my $epsilon = 0.000_001;
  Property {
      ##[ x &lt;- Float ]##
      return $tcon-&gt;retry if $x &lt; 0;
      $tcon-&gt;label(&quot;less than one&quot;) if $x &lt; 1;
      my $sx = my_sqrt( $x );
      abs($sx * $sx - $x) &lt; $epsilon;
  }, name =&gt; &quot;my_sqrt satisfies defn of square root&quot;;
</pre>
<p>Because we don't want to deal with imaginary numbers, our square-root function is defined only over non-negative numbers. To make sure we don't accidentally check our property &quot;at&quot; a negative number, we use the following line to re-start the trial with a different input should the input we are given at first be negative:</p>

<pre>      return $tcon-&gt;retry if $x &lt; 0;
</pre>
<p>An interesting fact is that for all values <i>x</i> between zero and one, the square root of <i>x</i> is larger than <i>x</i> itself. Perhaps our implementation treats such values as a special case. In order to be confident that we are checking this case, we added the following line:</p>

<pre>      $tcon-&gt;label(&quot;less than one&quot;) if $x &lt; 1;
</pre>
<p>In the property-check output, we can see what percentage of the trials checked this case:</p>

<pre>  1..1
  ok 1 - 'my_sqrt satisfies defn of square root' (1000 attempts)
  #   1% less than one
</pre> <h3>Trivial cases</h3>
<p>Random-input generators may create some inputs that are trivial and don't provide much testing value. To make it easy to label such cases, you can use the following from within your behavior tests:</p>

<pre>    $tcon-&gt;trivial if ... ;
</pre>
<p>The above is exactly equivalent to the following:</p>

<pre>    $tcon-&gt;label(&quot;trivial&quot;) if ... ;
</pre> <h2>SEE ALSO</h2>
<p>Test::LectroTest::Generator describes the many generators and generator combinators that you can use to define the test or condition spaces that you want LectroTest to search for bugs.</p>
<p>Test::LectroTest::TestRunner describes the objects that check your properties and tells you how to turn their control knobs. You'll want to look here if you're interested in customizing the testing procedure.</p> <h2>HERE BE SOURCE FILTERS</h2>
<p>The special syntax used to specify generator bindings relies upon a source filter (see Filter::Util::Call). If you don't want to use the syntax, you can disable the filter like so:</p>

<pre>    use Test::LectroTest::Property qw( NO_FILTER );
</pre> <h2>AUTHOR</h2>
<p>Tom Moertel (tom@moertel.com)</p> <h2>INSPIRATION</h2>
<p>The LectroTest project was inspired by Haskell's QuickCheck module by Koen Claessen and John Hughes: http://www.cs.chalmers.se/~rjmh/QuickCheck/.</p> <h2>COPYRIGHT and LICENSE</h2>
<p>Copyright (c) 2004-13 by Thomas G Moertel. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
