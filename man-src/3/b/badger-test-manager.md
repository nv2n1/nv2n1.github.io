---
title: "Badger::Test::Manager(3)"
name: "badger-test-manager"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-test-manager/"
description: "Badger::Test::Manager – test manager module"
---

<p>Badger::Test::Manager – test manager module</p> <h2>SYNOPSIS</h2>
<pre><code>    use Badger::Test::Manager;
    # object methods
    my $manager = Badger::Test::Manager-&gt;new( plan =&gt; 7 );
    $manager-&gt;ok($bool, 'This is a test');
    $manager-&gt;pass('This is ok');
    $manager-&gt;fail('This is not ok');
    $manager-&gt;is($this, $this, 'This and that are equal');
    $manager-&gt;isnt($this, $this, 'This and that are not equal');
    $manager-&gt;like($this, qr/that/, 'This is matched by that');
    $manager-&gt;unlike($this, qr/that/, 'This is not matched by that');
    # class methods
    Badger::Test::Manager-&gt;plan(7);
    Badger::Test::Manager-&gt;ok($bool, 'This is a test');
    Badger::Test::Manager-&gt;pass('This is ok');
    Badger::Test::Manager-&gt;fail('This is not ok');
    # ... plus is(), isnt(), like() unlike() methods, as above</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a simple test manager for Badger::Test.</p> <h2>METHODS</h2>
<p>All methods can be called as class methods or object methods. In the case of class methods, they are called against a prototype object returned by the <b>prototype()</b> method inherited from Badger::Prototype.</p> <h3>plan($tests)</h3>
<p>How many tests you plan to run. An error will be thrown if you try to call this method twice.</p> <h3>result($flag,@args)</h3>
<p>Low-level method to generate a test result.</p> <h3>ok($flag, $name)</h3>
<p>Report on the success or failure of a test:</p>

<pre>    $manager-&gt;ok(1, 'This is good');
    $manager-&gt;ok(0, 'This is bad');
</pre> <h3>is($this, $that, $name)</h3>
<p>Test if the first two arguments are equal.</p>

<pre>    $manager-&gt;is($this, $that, &quot;This and that are equal&quot;);
</pre> <h3>isnt($this, $that, $name)</h3>
<p>Test if the first two arguments are not equal.</p>

<pre>    $manager-&gt;isnt($this, $that, &quot;This and that are equal&quot;);
</pre> <h3>like($text, qr/regex/, $name)</h3>
<p>Test if the first argument is matched by the regex passed as the second argument.</p>

<pre>    $manager-&gt;like($this, qr/like that/i, &quot;This and that are alike&quot;);
</pre> <h3>unlike($text, qr/regex/, $name)</h3>
<p>Test if the first argument is not matched by the regex passed as the second argument.</p>

<pre>    $manager-&gt;unlike($this, qr/like that/i, &quot;This and that are unalike&quot;);
</pre> <h3>pass($name)</h3>
<p>Pass a test.</p>

<pre>    $manager-&gt;pass('Module Loaded');
</pre> <h3>fail($name)</h3>
<p>Fail a test.</p>

<pre>    $manager-&gt;fail('Stonehenge crushed by a dwarf');
</pre> <h3>skip($reason)</h3>
<p>Skip a single test.</p>

<pre>    $manager-&gt;skip(&quot;We don't have that piece of scenery any more&quot;);
</pre> <h3>skip_some($number,$reason)</h3>
<p>Skip a number of tests.</p>

<pre>    $manager-&gt;skip_some(11, &quot;We don't have that piece of scenery any more&quot;);
</pre> <h3>skip_rest(,$reason)</h3>
<p>Skip any remaining tests.</p>

<pre>    $manager-&gt;skip_rest(&quot;We don't have that piece of scenery any more&quot;);
</pre> <h3>skip_all($reason)</h3>
<p>Skip all tests. This should be called instead of <b>plan()</b></p>

<pre>    $manager-&gt;skip_all(&quot;We don't have that piece of scenery any more&quot;);
</pre> <h3>colour($flag)</h3>
<p>Method to enable or disable colour mode.</p> <h3>color($flag)</h3>
<p>An alias for <b>colour()</b>.</p> <h2>INTERNAL METHODS</h2> <h3><b>finish()</b></h3>
<p>This method is called automatically when the &quot;Badger::Test::Manager&quot; object is destroyed. It flushes any pending tests, performs any final sanity checks and prints a summary if requested.</p> <h3><b>flush()</b></h3>
<p>This methods flushes any cached test results. You don't need to worry about it.</p> <h3><b>summary()</b></h3>
<p>This method generates a final summary of the tests</p> <h3><b>test_msg()</b></h3>
<p>Used to generate the test messages displayed via the Badger::Base <b>messages()</b> method. The message formats are defined in the $MESSAGES package variable.</p> <h3><b>test_name()</b></h3>
<p>Use to generate a name for a test if one isn't explicitly provided.</p> <h3>different($expect,$result)</h3>
<p>This method is call when a test find a result that doesn't match the expected value. If &quot;Algorithm::Diff&quot; is installed on your machine, it will generate a message showing how the output and expected values differ.</p>
<p>Otherwise it will generate a regular message reporting the mismatch.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996-2009 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Badger::Test</p>
