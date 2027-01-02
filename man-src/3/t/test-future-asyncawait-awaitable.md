---
title: "Test::Future::AsyncAwait::Awaitable(3)"
name: "test-future-asyncawait-awaitable"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-future-asyncawait-awaitable/"
description: "\"Test::Future::AsyncAwait::Awaitable\" – conformance tests for awaitable role API"
---

<p>&quot;Test::Future::AsyncAwait::Awaitable&quot; – conformance tests for awaitable role API</p> <h2>SYNOPSIS</h2>
<pre><code>   use Test::More;
   use Test::Future::AsyncAwait::Awaitable;
   use My::Future::Subclass;
   test_awaitable "My subclass of Future",
      class =&gt; "My::Future::Subclass";
   done_testing;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a single test function, which runs a suite of subtests to check that a given class provides a useable implementation of the Future::AsyncAwait::Awaitable role. It runs tests that simulate various ways in which Future::AsyncAwait will try to use an instance of this class, to check that the implementation is valid.</p> <h2>FUNCTIONS</h2> <h3>test_awaitable</h3>
<pre>   test_awaitable( $title, %args );
</pre>
<p>Runs the API conformance tests. $title is printed in the test description output so should be some human-friendly string.</p>
<p>Takes the following named arguments:</p>
<dl> 
<dt>class =&gt; STRING</dt> 
<dd>Gives the name of the class. This is the class on which the &quot;AWAIT_NEW_DONE&quot; and &quot;AWAIT_NEW_FAIL&quot; methods will be invoked.</dd> 
<dt>new =&gt; CODE</dt> 
<dd>Optional. Gives a callback function to invoke to construct a new pending instance; used by the tests to create pending instances that would be passed into the &quot;await&quot; keyword. As this is not part of the API as such, the test code does not rely on being able to directly perform it via the API. <p>This argument is optional; if not provided the tests will simply try to invoke the regular &quot;new&quot; constructor on the given class name. For most implementations this should be sufficient.</p>  <pre>   $f = $new-&gt;();
    </pre> </dd> 
<dt>cancel =&gt; CODE</dt> 
<dd>Optional. Gives a callback function to invoke to cancel a pending instance, if the implementation provides cancellation semantics. If this callback is provided then an extra subtest suite is run to check the API around cancellation.  <pre>   $cancel-&gt;( $f );
    </pre> </dd> 
<dt>force =&gt; CODE</dt> 
<dd>Optional. Gives a callback function to invoke to wait for a promise to invoke its on-ready callbacks. Some future-like implementations will run these immediately when the future is marked as done or failed, and so this callback will not be required. Other implementations will defer these invocations, perhaps until the next tick of an event loop or similar. In the latter case, these implementations should provide a way for the test to wait for this to happen.  <pre>   $force-&gt;( $f );
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
