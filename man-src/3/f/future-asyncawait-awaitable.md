---
title: "Future::AsyncAwait::Awaitable(3)"
name: "future-asyncawait-awaitable"
section: "3"
letter: "f"
url: "/docs/linux/man/3-future-asyncawait-awaitable/"
description: "\"Future::AsyncAwait::Awaitable\" – the interface required by \"Future::AsyncAwait\""
---

<p>&quot;Future::AsyncAwait::Awaitable&quot; – the interface required by &quot;Future::AsyncAwait&quot;</p> <h2>DESCRIPTION</h2>
<p>This module documents the method interface required by &quot;Future::AsyncAwait&quot; to operate on future instances returned by expressions invoked by the &quot;await&quot; keyword, and returned by functions declared by &quot;async sub&quot;. This information is largely of relevance to implementors of other module integrations, event systems, or similar. It is not necessary to make regular use of the syntax provided by the module when working with existing event systems.</p>
<p>The methods required by this interface are all capitalised and prefixed with &quot;AWAIT_...&quot;, ensuring they are unlikely to clash with existing methods on a class which may have differing semantics.</p> <h3>Role::Tiny</h3>
<p>If Role::Tiny is available, this module declares itself to be a role that requires the following named methods. The role supplies no code to the applied class, but can be useful for checking that you have in fact implemented all of the required methods.</p> <h3>Conformance Test</h3>
<p>To assist implementors of alternative future-like classes, an API conformance test suite is provided by Test::Future::AsyncAwait::Awaitable. You may find this useful to check that your implementation is suitable.</p> <h2>CONSTRUCTORS</h2>
<p>The following methods are expected to create new future instances. They make use of the class set by the prevailing &quot;future_class&quot; import argument, if set, or default to &quot;Future&quot; if not.</p> <h3>AWAIT_NEW_DONE</h3>
<p>Generate a new immediate future that is successful. The future will already be ready and have the list of values set as its result.</p>

<pre>   $f = $CLASS-&gt;AWAIT_NEW_DONE( @results );
   # $f-&gt;AWAIT_IS_READY will be true
   # $f-&gt;AWAIT_GET will return @results
</pre> <h3>AWAIT_NEW_FAIL</h3>
<p>Generate a new immediate future that is failed. The future will already be ready and invoking the &quot;AWAIT_GET&quot; method will throw the given exception.</p>

<pre>   $f = $CLASS-&gt;AWAIT_NEW_FAIL( $message );
   # $f-&gt;AWAIT_IS_READY will be true
   # $f-&gt;AWAIT_GET will throw $message
</pre> <h2>INSTANCE METHODS</h2> <h3>AWAIT_CLONE</h3>
<p>Generate a new pending future of the same type as an existing one, which is not modified by doing so. It will only be invoked on instances that are currently pending.</p>

<pre>   $new_f = $f-&gt;AWAIT_CLONE;
</pre>
<p>If the instance has any fields that are required for successful operation (such as application-wide context or event system components) these ought to be copied. The method should not otherwise copy any per-instance state such as pending callbacks or partial results.</p> <h3>AWAIT_DONE</h3>
<p>Sets the success result of an existing still-pending future. It will only be invoked on future instances that are currently pending.</p>

<pre>   $f-&gt;AWAIT_DONE( @results );
   # $f-&gt;AWAIT_IS_READY will now be true
   # $f-&gt;AWAIT_GET will now return @results
</pre> <h3>AWAIT_FAIL</h3>
<p>Sets the failure result of an existing still-pending future. It will only be invoked on future instances that are currently pending.</p>

<pre>   $f-&gt;AWAIT_FAIL( $message );
   # $f-&gt;AWAIT_IS_READY will now be true
   # $f-&gt;AWAIT_GET will now throw $message
</pre> <h3>AWAIT_IS_READY</h3>
<p>Returns true if a future is ready (successful, failed or cancelled); false if still pending.</p>

<pre>   $bool = $f-&gt;AWAIT_IS_READY;
</pre> <h3>AWAIT_IS_CANCELLED</h3>
<p>Returns true is a future has already been cancelled; false if still pending, successful or failed.</p>

<pre>   $bool = $f-&gt;AWAIT_IS_CANCELLED;
</pre>
<p>An implementation that does not support cancellation can simply return a constant false here:</p>

<pre>   sub AWAIT_IS_CANCELLED { 0 }
</pre> <h3>AWAIT_GET</h3>
<p>Yields the result of a successful future (or just the first value if called in scalar context). Throws the failure message as an exception if called on a a failed one. Will not be invoked on a pending or cancelled future.</p>

<pre>   @result = $f-&gt;AWAIT_GET;
   $result = $f-&gt;AWAIT_GET;
   $f-&gt;AWAIT_GET;
</pre> <h3>AWAIT_ON_READY</h3>
<p>Attach a new CODE reference to be invoked when the future becomes ready (by success or failure). The arguments and context that $code is invoked with are unspecified.</p>

<pre>   $f-&gt;AWAIT_ON_READY( $code );
</pre> <h3>AWAIT_CHAIN_CANCEL</h3>
<p>Attach a future instance to be cancelled when another one is cancelled.</p>

<pre>   $f1-&gt;AWAIT_CHAIN_CANCEL( $f2 );
</pre>
<p>When $f1 is cancelled, then $f2 is cancelled. There is no link from $f2 back to $f1 - whenever $f2 changes state here, nothing special happens to $f1.</p>
<p>An implementation that does not support cancellation can simply ignore this method.</p>

<pre>   sub AWAIT_CHAIN_CANCEL { }
</pre>
<p>An older version of this API specification named this &quot;AWAIT_ON_CANCEL&quot;, but that name will be repurposed for attaching code blocks in a later version.</p> <h3>AWAIT_ON_CANCEL</h3>
<p>Attach a new CODE reference to be invoked when the future is cancelled.</p>

<pre>   $f-&gt;AWAIT_ON_CANCEL( $code );
</pre>
<p>An implementation that does not support cancellation can simply ignore this method.</p>

<pre>   sub AWAIT_ON_CANCEL { }
</pre> <h3>AWAIT_WAIT</h3>
<p>Called by the toplevel &quot;await&quot; expression in order to run the event system and wait for the instance to be ready. It should return results or throw an exception in the same manner as &quot;AWAIT_GET&quot;.</p>

<pre>   @result = $f-&gt;AWAIT_WAIT;
   $result = $f-&gt;AWAIT_WAIT;
   $f-&gt;AWAIT_WAIT;
</pre> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
