---
title: "Test::LectroTest::Tutorial(3)"
name: "test-lectrotest-tutorial"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-lectrotest-tutorial/"
description: "Test::LectroTest::Tutorial – How to use LectroTest to test your software"
---

<p>Test::LectroTest::Tutorial – How to use LectroTest to test your software</p> <h2>VERSION</h2>
<p>version 0.5001</p> <h2>SYNOPSIS</h2>
<p>LectroTest is an automated, specification-based testing system. To use it, declare properties that specify the expected behavior of your software. Then invoke LectroTest to test whether those properties hold.</p><pre><code>LectroTest does this by running repeated random trials against your software. If LectroTest finds that a property doesn't hold, it emits the counterexample that "broke" your software. You can then plug the counterexample into your software to debug the problem. (It's also a good idea to add the counterexample to your list of regression tests.)</code></pre><h2>OVERVIEW</h2>
<p>Think of your software's behavior as a haystack that you're searching for needles. Each error is a needle. You want to find the needles and remove of them. LectroTest will search the haystack for you -- it's nice that way -- but first you must tell it about the shape of the haystack and how to recognize a needle when it sees one.</p> <h3>The Haystack</h3>
<p>The shape of the haystack is defined by a set of &quot;generator bindings,&quot; in which variables are bound to the output of value generators:</p>

<pre>  x &lt;- Int, c &lt;- Char( charset=&gt;&quot;A-Z&quot; )
</pre>
<p>The above can be read, &quot;For all integers <i>x</i> and all characters <i>c</i> in the range A through Z.&quot; The idea is that each unique instance of the pair (<i>x, c</i>) specifies a point in the haystack that we can search for needles.</p> <h3>The Needle Recognizer</h3>
<p>The &quot;needle recognizer&quot; is defined by a snippet of code that uses the bound variables to inspect a given point in the haystack. It returns a &quot;thumbs up&quot; (true) if the point is free of needles or a &quot;thumbs down&quot; (false) if it finds a needle:</p>

<pre>  the_thing_we_are_testing($x, $c) &gt;= 0;
</pre>
<p>The above asserts for each point in the haystack that the output of the function &quot;the_thing_we_are_testing&quot; must be non-negative.</p> <h3>Put them together to make a Property</h3>
<p>The generator bindings and needle recognizer are combined to make a property:</p>

<pre>  Property {
    ##[ x &lt;- Int, c &lt;- Char( charset=&gt;&quot;A-Z&quot; ) ]##
    the_thing_we_are_testing($x, $c) &gt;= 0;
  }, name =&gt; &quot;the_thing_we_are_testing(...) is non-negative&quot;;
</pre>
<p>You'll note that we also added a meaningful name. Although not strictly required, it's an excellent practice that makes life easier. (You'll also note that we placed the generator bindings inside of the magic delimiters &quot;##[ ]##&quot;. This tells Perl that our bindings are bindings and not regular Perl code.)</p>
<p>We can read the above property like so: &quot;For all integers <i>x</i> and all characters <i>c</i> in the range A through Z, we assert that &quot;the_thing_we_are_testing&quot; is non-negative.&quot;</p> <h3>Testing whether your Properties hold</h3>
<p>After you define properties for your software, just add them to a small Perl program that uses the Test::LectroTest module:</p>

<pre>  # MyProperties.l.t
  use MyModule;  # provides the_thing_we_are_testing
  use Test::LectroTest;
  Property {
    ##[ x &lt;- Int, c &lt;- Char( charset=&gt;&quot;A-Z&quot; ) ]##
    the_thing_we_are_testing($x, $c) &gt;= 0;
  }, name =&gt; &quot;the_thing_we_are_testing(...) is non-negative&quot;;
</pre>
<p>Then you can test your properties simply by running the program:</p>

<pre>  $ perl MyProperties.l.t
</pre>
<p>If your properties check out, you'll see something like this:</p>

<pre>  1..1
  ok 1 - 'the_thing_we_are_testing(...) is non-negative' (1000 attempts)
</pre>
<p>If something goes wrong, however, LectroTest will tell you where it happened:</p>

<pre>  1..1
  not ok 1 - 'the_thing_we_are_testing(...) is non-negative' \
    falsified in 23 attempts
  # Counterexample:
  # $x = 4
  # $c = &quot;R&quot;
</pre>
<p>What this says is that at the point (<i>x</i>=4, <i>c</i>=&quot;R&quot;) in the haystack, there is a needle (i.e., your property doesn't hold). With this information, you can examine your code to determine the cause of the error.</p> <h2>LET'S DO IT!</h2>
<p>Now that we have big-picture understanding of &quot;LectroTesting,&quot; let's try a few examples together.</p>
<p>[TODO: write the step-by-step tutorial examples. For now, take a look at the slides from my LectroTest talk for two such examples. The slides are available at the LectroTest Home.]</p> <h2>SEE ALSO</h2>
<p>Test::LectroTest gives a quick overview of automatic, specification-based testing with LectroTest.</p>
<p>Test::LectroTest::Property explains in detail what you can put inside of your property specifications.</p>
<p>Test::LectroTest::Generator describes the many generators and generator combinators that you can use to define the shapes of the haystacks you encounter during your testing adventures.</p>
<p>Test::LectroTest::TestRunner describes the objects that check your properties and tells you how to turn their control knobs. You'll want to look here if you're interested in customizing the testing procedure.</p> <h2>AUTHOR</h2>
<p>Tom Moertel (tom@moertel.com)</p> <h2>INSPIRATION</h2>
<p>The LectroTest project was inspired by Haskell's QuickCheck module by Koen Claessen and John Hughes: http://www.cs.chalmers.se/~rjmh/QuickCheck/.</p> <h2>COPYRIGHT and LICENSE</h2>
<p>Copyright (c) 2004-13 by Thomas G Moertel. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
