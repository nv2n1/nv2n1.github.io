---
title: "Test::Future::Deferred(3)"
name: "test-future-deferred"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-future-deferred/"
description: "\"Test::Future::Deferred\" – a future which completes later"
---

<p>&quot;Test::Future::Deferred&quot; – a future which completes later</p> <h2>SYNOPSIS</h2>
<pre><code>   my $future = Test::Future::Deferred-&gt;done_later( 1, 2, 3 );
   # Future is not ready yet
   my @result = $future-&gt;get;</code></pre><h2>DESCRIPTION</h2>
<p>This subclass of Future provides two new methods and an implementation of the &quot;await&quot; interface, which allows the futures to appear pending at first, but then to complete when &quot;get&quot; is called at the toplevel on one of them.</p>
<p>This behaviour is useful in unit tests to check that behaviour of a module under test is correct even with non-immediate futures, as it allows a future to easily be constructed that will complete &quot;soon&quot;, but not yet, without needing an event loop.</p>
<p>Because these futures provide their own &quot;await&quot; method, they shouldn't be mixed in the same program with other kinds of futures from real event systems or similar.</p> <h2>METHODS</h2> <h3>flush</h3>
<pre>   Test::Future::Deferred-&gt;flush
</pre>
<p><i>Since version 0.52.</i></p>
<p>Invokes all of the currently-pending deferrals, allowing any &quot;later&quot;-queued activities to take place.</p> <h3>done_later</h3>
<pre>   $f-&gt;done_later( @args );
</pre>
<p>Equivalent to invoking the regular &quot;done&quot; method as part of the &quot;await&quot; operation called on the toplevel future. This makes the future complete with the given result, but only when &quot;get&quot; is called.</p> <h3>fail_later</h3>
<pre>   $f-&gt;fail_later( $message, $category, @details );
</pre>
<p>Equivalent to invoking the regular &quot;fail&quot; method as part of the &quot;await&quot; operation called on the toplevel future. This makes the future complete with the given failure, but only when &quot;get&quot; is called. As the &quot;failure&quot; method also waits for completion of the future, then it will return the failure message given here also.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
