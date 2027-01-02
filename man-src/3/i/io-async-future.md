---
title: "IO::Async::Future(3)"
name: "io-async-future"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-async-future/"
description: "\"IO::Async::Future\" – use Future with IO::Async"
---

<p>&quot;IO::Async::Future&quot; – use Future with IO::Async</p> <h2>SYNOPSIS</h2>
<pre><code>   use Future::AsyncAwait;
   use IO::Async::Loop;
   my $loop = IO::Async::Loop-&gt;new;
   my $future = $loop-&gt;new_future;
   $loop-&gt;watch_time( after =&gt; 3, code =&gt; sub { $future-&gt;done( "Done" ) } );
   print await( $future ), "\n";</code></pre><h2>DESCRIPTION</h2>
<p>This subclass of Future stores a reference to the IO::Async::Loop instance that created it, allowing the &quot;await&quot; method to block until the Future is ready. These objects should not be constructed directly; instead the &quot;new_future&quot; method on the containing Loop should be used.</p>
<p>For a full description on how to use Futures, see the Future documentation.</p> <h2>CONSTRUCTORS</h2>
<p>New &quot;IO::Async::Future&quot; objects should be constructed by using the following methods on the &quot;Loop&quot;. For more detail see the IO::Async::Loop documentation.</p>

<pre>   $future = $loop-&gt;new_future;
</pre>
<p>Returns a new pending Future.</p>

<pre>   $future = $loop-&gt;delay_future( %args );
</pre>
<p>Returns a new Future that will become done at a given time.</p>

<pre>   $future = $loop-&gt;timeout_future( %args );
</pre>
<p>Returns a new Future that will become failed at a given time.</p> <h2>METHODS</h2> <h3>loop</h3>
<pre>   $loop = $future-&gt;loop;
</pre>
<p>Returns the underlying IO::Async::Loop object.</p> <h3>done_later</h3>
<pre>   $future-&gt;done_later( @result );
</pre>
<p>A shortcut to calling the &quot;done&quot; method in a &quot;later&quot; idle watch on the underlying Loop object. Ensures that a returned Future object is not ready immediately, but will wait for the next IO round.</p>
<p>Like &quot;done&quot;, returns $future itself to allow easy chaining.</p> <h3>fail_later</h3>
<pre>   $future-&gt;fail_later( $exception, @details );
</pre>
<p>A shortcut to calling the &quot;fail&quot; method in a &quot;later&quot; idle watch on the underlying Loop object. Ensures that a returned Future object is not ready immediately, but will wait for the next IO round.</p>
<p>Like &quot;fail&quot;, returns $future itself to allow easy chaining.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
