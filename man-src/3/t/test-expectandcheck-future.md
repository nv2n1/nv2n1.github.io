---
title: "Test::ExpectAndCheck::Future(3)"
name: "test-expectandcheck-future"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-expectandcheck-future/"
description: "\"Test::ExpectAndCheck::Future\" – \"expect/check\"-style unit testing with \"Future\"-returning methods"
---

<p>&quot;Test::ExpectAndCheck::Future&quot; – &quot;expect/check&quot;-style unit testing with &quot;Future&quot;-returning methods</p> <h2>SYNOPSIS</h2>
<pre><code>   use Test::More;
   use Test::ExpectAndCheck::Future;
   use Future::AsyncAwait;
   my ( $controller, $mock ) = Test::ExpectAndCheck::Future-&gt;create;
   {
      $controller-&gt;expect( act =&gt; 123, 45 )
         -&gt;will_done( 678 );
      is( await $mock-&gt;act( 123, 45 ), 678, '$mock-&gt;act yields result' );
      $controller-&gt;check_and_clear( '-&gt;act' );
   }
   done_testing;</code></pre><h2>DESCRIPTION</h2>
<p>This package creates objects that assist in writing unit tests with mocked object instances. Each mocked instance will expect to receive a given list of method calls. Each method call is checked that it received the right arguments, and will return a Future instance to yield the prescribed result. At the end of each test, each object is checked to ensure all the expected methods were called.</p>
<p>It is a variation of Test::ExpectAndCheck, assistance around the results of invoked methods. Every invoked method will return a Future instance. The &quot;will_done&quot; or &quot;will_fail&quot; method can then set the desired eventual result of that future instance for each expectation.</p>
<p>These return instances are implemented using Test::Future::Deferred, so they are not immediately ready. Instead they will only become ready after a toplevel &quot;await&quot; expression or call to the &quot;get&quot; method. This should help unit tests to run similarly to real-world behaviour, where most futures returned by real-world interfaces (such as IO systems) would not be immediately ready. This behaviour can be switched off for individual expectations by using the &quot;immediately&quot; method.</p> <h2>EXPECTATIONS</h2> <h3>will_done</h3>
<pre>   $exp-&gt;will_done( @result );
</pre>
<p><i>Since version 0.04.</i></p>
<p>Sets that method call will return a &quot;Future&quot; instance which will succeed with the given result.</p> <h3>will_fail</h3>
<pre>   $exp-&gt;will_fail( $message, $category, @more );
</pre>
<p><i>Since version 0.04.</i></p>
<p>Sets that method call will return a &quot;Future&quot; instance which will fail with the given message, and optionally category name and extra details.</p> <h3>immediately</h3>
<pre>   $exp-&gt;will_done( ... )-&gt;immediately;
   $exp-&gt;will_fail( ... )-&gt;immediately;
</pre>
<p><i>Since version 0.02.</i></p>
<p>Switches this expectation to return an immediate future, rather than a deferred one.</p> <h3>remains_pending</h3>
<pre>   $exp-&gt;remains_pending;
</pre>
<p><i>Since version 0.03.</i></p>
<p>Sets that the future returned by this method will not complete and simply remain pending.</p> <h3>will_also_later</h3>
<pre>   $exp-&gt;will_also_later( sub { ... } );
</pre>
<p><i>Since version 0.04.</i></p>
<p>Adds extra code which will run when the expected method is called, after the returned future has completed. This is performed by the use of &quot;Test::Future::Deferred&quot;.</p>
<p>When invoked, the code body is invoked in void context with no additional arguments.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
