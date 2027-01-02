---
title: "Test::Future(3)"
name: "test-future"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-future/"
description: "\"Test::Future\" – unit test assertions for Future instances"
---

<p>&quot;Test::Future&quot; – unit test assertions for Future instances</p> <h2>SYNOPSIS</h2>
<pre><code>   use Test::More tests =&gt; 2;
   use Test::Future;
   no_pending_futures {
      my $f = some_function();
      is( $f-&gt;get, "result", 'Result of the some_function()' );
   } 'some_function() leaves no pending Futures';</code></pre><h2>DESCRIPTION</h2>
<p>This module provides unit testing assertions that may be useful when testing code based on, or using Future instances or subclasses.</p> <h2>FUNCTIONS</h2> <h3>no_pending_futures</h3>
<pre>   no_pending_futures( \&amp;code, $name );
</pre>
<p><i>Since version 0.29.</i></p>
<p>Runs the given block of code, while keeping track of every &quot;Future&quot; instance constructed while doing so. After the code has returned, each of these instances are inspected to check that they are not still pending. If they are all either ready (by success or failure) or cancelled, the test will pass. If any are still pending then the test fails.</p>
<p>If Devel::MAT is installed, it will be used to write a memory state dump after a failure. It will create a <i>.pmat</i> file named the same as the unit test, but with the trailing <i>.t</i> suffix replaced with <i>-TEST.pmat</i> where &quot;TEST&quot; is the number of the test that failed (in case there was more than one). A list of addresses of &quot;Future&quot; instances that are still pending is also printed to assist in debugging the issue.</p>
<p>It is not an error if the code does not construct any &quot;Future&quot; instances at all. The block of code may contain other testing assertions; they will be run before the assertion by &quot;no_pending_futures&quot; itself.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
