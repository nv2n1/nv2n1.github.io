---
title: "Future(3)"
name: "future"
section: "3"
letter: "f"
url: "/docs/linux/man/3-future/"
description: "\"Future\" – represent an operation awaiting completion"
---

<p>&quot;Future&quot; – represent an operation awaiting completion</p> <h2>SYNOPSIS</h2>
<pre><code>   my $future = Future-&gt;new;
   perform_some_operation(
      on_complete =&gt; sub {
         $future-&gt;done( @_ );
      }
   );
   $future-&gt;on_ready( sub {
      say "The operation is complete";
   } );</code></pre><h2>DESCRIPTION</h2>
<p>A &quot;Future&quot; object represents an operation that is currently in progress, or has recently completed. It can be used in a variety of ways to manage the flow of control, and data, through an asynchronous program.</p>
<p>Some futures represent a single operation and are explicitly marked as ready by calling the &quot;done&quot; or &quot;fail&quot; methods. These are called &quot;leaf&quot; futures here, and are returned by the &quot;new&quot; constructor.</p>
<p>Other futures represent a collection of sub-tasks, and are implicitly marked as ready depending on the readiness of their component futures as required. These are called &quot;convergent&quot; futures here as they converge control and data-flow back into one place. These are the ones returned by the various &quot;wait_*&quot; and &quot;need_*&quot; constructors.</p>
<p>It is intended that library functions that perform asynchronous operations would use future objects to represent outstanding operations, and allow their calling programs to control or wait for these operations to complete. The implementation and the user of such an interface would typically make use of different methods on the class. The methods below are documented in two sections; those of interest to each side of the interface.</p>
<p>It should be noted however, that this module does not in any way provide an actual mechanism for performing this asynchronous activity; it merely provides a way to create objects that can be used for control and data flow around those operations. It allows such code to be written in a neater, forward-reading manner, and simplifies many common patterns that are often involved in such situations.</p>
<p>See also Future::Utils which contains useful loop-constructing functions, to run a future-returning function repeatedly in a loop.</p>
<p>Unless otherwise noted, the following methods require at least version <i>0.08</i>.</p> <h3>FAILURE CATEGORIES</h3>
<p>While not directly required by &quot;Future&quot; or its related modules, a growing convention of &quot;Future&quot;-using code is to encode extra semantics in the arguments given to the &quot;fail&quot; method, to represent different kinds of failure.</p>
<p>The convention is that after the initial message string as the first required argument (intended for display to humans), the second argument is a short lowercase string that relates in some way to the kind of failure that occurred. Following this is a list of details about that kind of failure, whose exact arrangement or structure are determined by the failure category. For example, IO::Async and Net::Async::HTTP use this convention to indicate at what stage a given HTTP request has failed:</p>

<pre>   -&gt;fail( $message, http =&gt; ... )  # an HTTP-level error during protocol
   -&gt;fail( $message, connect =&gt; ... )  # a TCP-level failure to connect a
                                       # socket
   -&gt;fail( $message, resolve =&gt; ... )  # a resolver (likely DNS) failure
                                       # to resolve a hostname
</pre>
<p>By following this convention, a module remains consistent with other &quot;Future&quot;-based modules, and makes it easy for program logic to gracefully handle and manage failures by use of the &quot;catch&quot; method.</p> <h3>SUBCLASSING</h3>
<p>This class easily supports being subclassed to provide extra behavior, such as giving the &quot;get&quot; method the ability to block and wait for completion. This may be useful to provide &quot;Future&quot; subclasses with event systems, or similar.</p>
<p>Each method that returns a new future object will use the invocant to construct its return value. If the constructor needs to perform per-instance setup it can override the &quot;new&quot; method, and take context from the given instance.</p>

<pre>   sub new
   {
      my $proto = shift;
      my $self = $proto-&gt;SUPER::new;
      if( ref $proto ) {
         # Prototype was an instance
      }
      else {
         # Prototype was a class
      }
      return $self;
   }
</pre>
<p>If an instance overrides the &quot;await&quot; method, this will be called by &quot;get&quot; and &quot;failure&quot; if the instance is still pending.</p>
<p>In most cases this should allow future-returning modules to be used as if they were blocking call/return-style modules, by simply appending a &quot;get&quot; call to the function or method calls.</p>

<pre>   my ( $results, $here ) = future_returning_function( @args )-&gt;get;
</pre> <h3>DEBUGGING</h3>
<p>By the time a &quot;Future&quot; object is destroyed, it ought to have been completed or cancelled. By enabling debug tracing of objects, this fact can be checked. If a future object is destroyed without having been completed or cancelled, a warning message is printed.</p>

<pre>   $ PERL_FUTURE_DEBUG=1 perl -MFuture -E 'my $f = Future-&gt;new'
   Future=HASH(0xaa61f8) was constructed at -e line 1 and was lost near -e line 0 before it was ready.
</pre>
<p>Note that due to a limitation of perl's &quot;caller&quot; function within a &quot;DESTROY&quot; destructor method, the exact location of the leak cannot be accurately determined. Often the leak will occur due to falling out of scope by returning from a function; in this case the leak location may be reported as being the line following the line calling that function.</p>

<pre>   $ PERL_FUTURE_DEBUG=1 perl -MFuture
   sub foo {
      my $f = Future-&gt;new;
   }
   foo();
   print &quot;Finished\n&quot;;
   Future=HASH(0x14a2220) was constructed at - line 2 and was lost near - line 6 before it was ready.
   Finished
</pre>
<p>A warning is also printed in debug mode if a &quot;Future&quot; object is destroyed that completed with a failure, but the object believes that failure has not been reported anywhere.</p>

<pre>   $ PERL_FUTURE_DEBUG=1 perl -Mblib -MFuture -E 'my $f = Future-&gt;fail(&quot;Oops&quot;)'
   Future=HASH(0xac98f8) was constructed at -e line 1 and was lost near -e line 0 with an unreported failure of: Oops
</pre>
<p>Such a failure is considered reported if the &quot;get&quot; or &quot;failure&quot; methods are called on it, or it had at least one &quot;on_ready&quot; or &quot;on_fail&quot; callback, or its failure is propagated to another &quot;Future&quot; instance (by a sequencing or converging method).</p> <h3>Future::AsyncAwait::Awaitable ROLE</h3>
<p>Since version 0.43 this module provides the Future::AsyncAwait::Awaitable API. Subclass authors should note that several of the API methods are provided by special optimised internal methods, which may require overriding in your subclass if your internals are different from that of this module.</p> <h2>CONSTRUCTORS</h2> <h3>new</h3>
<pre>   $future = Future-&gt;new;
   $future = $orig-&gt;new;
</pre>
<p>Returns a new &quot;Future&quot; instance to represent a leaf future. It will be marked as ready by any of the &quot;done&quot;, &quot;fail&quot;, or &quot;cancel&quot; methods. It can be called either as a class method, or as an instance method. Called on an instance it will construct another in the same class, and is useful for subclassing.</p>
<p>This constructor would primarily be used by implementations of asynchronous interfaces.</p> <h3>done <i>(class method)</i></h3> <h3>fail <i>(class method)</i></h3>
<pre>   $future = Future-&gt;done( @values );
   $future = Future-&gt;fail( $exception, $category, @details );
</pre>
<p><i>Since version 0.26.</i></p>
<p>Shortcut wrappers around creating a new &quot;Future&quot; then immediately marking it as done or failed.</p> <h3>wrap</h3>
<pre>   $future = Future-&gt;wrap( @values );
</pre>
<p><i>Since version 0.14.</i></p>
<p>If given a single argument which is already a &quot;Future&quot; reference, this will be returned unmodified. Otherwise, returns a new &quot;Future&quot; instance that is already complete, and will yield the given values.</p>
<p>This will ensure that an incoming argument is definitely a &quot;Future&quot;, and may be useful in such cases as adapting synchronous code to fit asynchronous libraries driven by &quot;Future&quot;.</p> <h3>call</h3>
<pre>   $future = Future-&gt;call( \&amp;code, @args );
</pre>
<p><i>Since version 0.15.</i></p>
<p>A convenient wrapper for calling a &quot;CODE&quot; reference that is expected to return a future. In normal circumstances is equivalent to</p>

<pre>   $future = $code-&gt;( @args );
</pre>
<p>except that if the code throws an exception, it is wrapped in a new immediate fail future. If the return value from the code is not a blessed &quot;Future&quot; reference, an immediate fail future is returned instead to complain about this fact.</p> <h2>METHODS</h2>
<p>As there are a lare number of methods on this class, they are documented here in several sections.</p> <h2>INSPECTION METHODS</h2>
<p>The following methods query the internal state of a Future instance without modifying it or otherwise causing side-effects.</p> <h3>is_ready</h3>
<pre>   $ready = $future-&gt;is_ready;
</pre>
<p>Returns true on a leaf future if a result has been provided to the &quot;done&quot; method, failed using the &quot;fail&quot; method, or cancelled using the &quot;cancel&quot; method.</p>
<p>Returns true on a convergent future if it is ready to yield a result, depending on its component futures.</p> <h3>is_done</h3>
<pre>   $done = $future-&gt;is_done;
</pre>
<p>Returns true on a future if it is ready and completed successfully. Returns false if it is still pending, failed, or was cancelled.</p> <h3>is_failed</h3>
<pre>   $failed = $future-&gt;is_failed;
</pre>
<p><i>Since version 0.26.</i></p>
<p>Returns true on a future if it is ready and it failed. Returns false if it is still pending, completed successfully, or was cancelled.</p> <h3>is_cancelled</h3>
<pre>   $cancelled = $future-&gt;is_cancelled;
</pre>
<p>Returns true if the future has been cancelled by &quot;cancel&quot;.</p> <h3>state</h3>
<pre>   $str = $future-&gt;state;
</pre>
<p><i>Since version 0.36.</i></p>
<p>Returns a string describing the state of the future, as one of the three states named above; namely &quot;done&quot;, &quot;failed&quot; or &quot;cancelled&quot;, or &quot;pending&quot; if it is none of these.</p> <h2>IMPLEMENTATION METHODS</h2>
<p>These methods would primarily be used by implementations of asynchronous interfaces.</p> <h3>done</h3>
<pre>   $future-&gt;done( @result );
</pre>
<p>Marks that the leaf future is now ready, and provides a list of values as a result. (The empty list is allowed, and still indicates the future as ready). Cannot be called on a convergent future.</p>
<p>If the future is already cancelled, this request is ignored. If the future is already complete with a result or a failure, an exception is thrown.</p>
<p><i>Since version 0.45:</i> this method is also available under the name &quot;resolve&quot;.</p> <h3>fail</h3>
<pre>   $future-&gt;fail( $exception, $category, @details );
</pre>
<p>Marks that the leaf future has failed, and provides an exception value. This exception will be thrown by the &quot;get&quot; method if called.</p>
<p>The exception must evaluate as a true value; false exceptions are not allowed. A failure category name and other further details may be provided that will be returned by the &quot;failure&quot; method in list context.</p>
<p>If the future is already cancelled, this request is ignored. If the future is already complete with a result or a failure, an exception is thrown.</p>
<p>If passed a Future::Exception instance (i.e. an object previously thrown by the &quot;get&quot;), the additional details will be preserved. This allows the additional details to be transparently preserved by such code as</p>

<pre>   ...
   catch {
      return Future-&gt;fail($@);
   }
</pre>
<p><i>Since version 0.45:</i> this method is also available under the name &quot;reject&quot;.</p> <h3>die</h3>
<pre>   $future-&gt;die( $message, $category, @details );
</pre>
<p><i>Since version 0.09.</i></p>
<p>A convenient wrapper around &quot;fail&quot;. If the exception is a non-reference that does not end in a linefeed, its value will be extended by the file and line number of the caller, similar to the logic that &quot;die&quot; uses.</p>
<p>Returns the $future.</p> <h3>on_cancel</h3>
<pre>   $future-&gt;on_cancel( $code );
</pre>
<p>If the future is not yet ready, adds a callback to be invoked if the future is cancelled by the &quot;cancel&quot; method. If the future is already ready the method is ignored.</p>
<p>If the future is later cancelled, the callbacks will be invoked in the reverse order to that in which they were registered.</p>

<pre>   $on_cancel-&gt;( $future );
</pre>
<p>If passed another &quot;Future&quot; instance, the passed instance will be cancelled when the original future is cancelled. In this case, the reference is only strongly held while the target future remains pending. If it becomes ready, then there is no point trying to cancel it, and so it is removed from the originating future's cancellation list.</p> <h2>USER METHODS</h2>
<p>These methods would primarily be used by users of asynchronous interfaces, on objects returned by such an interface.</p> <h3>on_ready</h3>
<pre>   $future-&gt;on_ready( $code );
</pre>
<p>If the future is not yet ready, adds a callback to be invoked when the future is ready. If the future is already ready, invokes it immediately.</p>
<p>In either case, the callback will be passed the future object itself. The invoked code can then obtain the list of results by calling the &quot;get&quot; method.</p>

<pre>   $on_ready-&gt;( $future );
</pre>
<p>If passed another &quot;Future&quot; instance, the passed instance will have its &quot;done&quot;, &quot;fail&quot; or &quot;cancel&quot; methods invoked when the original future completes successfully, fails, or is cancelled respectively.</p>
<p>Returns the $future.</p> <h3>result</h3>
<pre>   @result = $future-&gt;result;
   $result = $future-&gt;result;
</pre>
<p><i>Since version 0.44.</i></p>
<p>If the future is ready and completed successfully, returns the list of results that had earlier been given to the &quot;done&quot; method on a leaf future, or the list of component futures it was waiting for on a convergent future. In scalar context it returns just the first result value.</p>
<p>If the future is ready but failed, this method raises as an exception the failure that was given to the &quot;fail&quot; method. If additional details were given to the &quot;fail&quot; method, an exception object is constructed to wrap them of type Future::Exception.</p>
<p>If the future was cancelled or is not yet ready an exception is thrown.</p> <h3>get</h3>
<pre>   @result = $future-&gt;get;
   $result = $future-&gt;get;
</pre>
<p>If the future is ready, returns the result or throws the failure exception as per &quot;result&quot;.</p>
<p>If it is not yet ready then &quot;await&quot; is invoked to wait for a ready state, and the result returned as above.</p> <h3>await</h3>
<pre>   $f = $f-&gt;await;
</pre>
<p><i>Since version 0.44.</i></p>
<p>Blocks until the future instance is no longer pending.</p>
<p>Returns the invocant future itself, so it is useful for chaining.</p>
<p>Usually, calling code would either force the future using &quot;get&quot;, or use either &quot;then&quot; chaining or &quot;async/await&quot; syntax to wait for results. This method is useful in cases where the exception-throwing part of &quot;get&quot; is not required, perhaps because other code will be testing the result using &quot;is_done&quot; or similar.</p>

<pre>   if( $f-&gt;await-&gt;is_done ) {
      ...
   }
</pre>
<p>This method is intended for subclasses to override. The default implementation will throw an exception if called on a still-pending instance.</p> <h3>block_until_ready</h3>
<pre>   $f = $f-&gt;block_until_ready;
</pre>
<p><i>Since version 0.40.</i></p>
<p>Now a synonym for &quot;await&quot;. New code should invoke &quot;await&quot; directly.</p> <h3>unwrap</h3>
<pre>   @values = Future-&gt;unwrap( @values );
</pre>
<p><i>Since version 0.26.</i></p>
<p>If given a single argument which is a &quot;Future&quot; reference, this method will call &quot;get&quot; on it and return the result. Otherwise, it returns the list of values directly in list context, or the first value in scalar. Since it involves an implicit blocking wait, this method can only be used on immediate futures or subclasses that implement &quot;await&quot;.</p>
<p>This will ensure that an outgoing argument is definitely not a &quot;Future&quot;, and may be useful in such cases as adapting synchronous code to fit asynchronous libraries that return &quot;Future&quot; instances.</p> <h3>on_done</h3>
<pre>   $future-&gt;on_done( $code );
</pre>
<p>If the future is not yet ready, adds a callback to be invoked when the future is ready, if it completes successfully. If the future completed successfully, invokes it immediately. If it failed or was cancelled, it is not invoked at all.</p>
<p>The callback will be passed the result passed to the &quot;done&quot; method.</p>

<pre>   $on_done-&gt;( @result );
</pre>
<p>If passed another &quot;Future&quot; instance, the passed instance will have its &quot;done&quot; method invoked when the original future completes successfully.</p>
<p>Returns the $future.</p> <h3>failure</h3>
<pre>   $exception = $future-&gt;failure;
   $exception, $category, @details = $future-&gt;failure;
</pre>
<p>If the future is ready, returns the exception passed to the &quot;fail&quot; method or &quot;undef&quot; if the future completed successfully via the &quot;done&quot; method.</p>
<p>If it is not yet ready then &quot;await&quot; is invoked to wait for a ready state.</p>
<p>If called in list context, will additionally yield the category name and list of the details provided to the &quot;fail&quot; method.</p>
<p>Because the exception value must be true, this can be used in a simple &quot;if&quot; statement:</p>

<pre>   if( my $exception = $future-&gt;failure ) {
      ...
   }
   else {
      my @result = $future-&gt;result;
      ...
   }
</pre> <h3>on_fail</h3>
<pre>   $future-&gt;on_fail( $code );
</pre>
<p>If the future is not yet ready, adds a callback to be invoked when the future is ready, if it fails. If the future has already failed, invokes it immediately. If it completed successfully or was cancelled, it is not invoked at all.</p>
<p>The callback will be passed the exception and other details passed to the &quot;fail&quot; method.</p>

<pre>   $on_fail-&gt;( $exception, $category, @details );
</pre>
<p>If passed another &quot;Future&quot; instance, the passed instance will have its &quot;fail&quot; method invoked when the original future fails.</p>
<p>To invoke a &quot;done&quot; method on a future when another one fails, use a CODE reference:</p>

<pre>   $future-&gt;on_fail( sub { $f-&gt;done( @_ ) } );
</pre>
<p>Returns the $future.</p> <h3>cancel</h3>
<pre>   $future-&gt;cancel;
</pre>
<p>Requests that the future be cancelled, immediately marking it as ready. This will invoke all of the code blocks registered by &quot;on_cancel&quot;, in the reverse order. When called on a convergent future, all its component futures are also cancelled. It is not an error to attempt to cancel a future that is already complete or cancelled; it simply has no effect.</p>
<p>Returns the $future.</p> <h2>SEQUENCING METHODS</h2>
<p>The following methods all return a new future to represent the combination of its invocant followed by another action given by a code reference. The combined activity waits for the first future to be ready, then may invoke the code depending on the success or failure of the first, or may run it regardless. The returned sequence future represents the entire combination of activity.</p>
<p>The invoked code could return a future, or a result directly.</p>
<p><i>Since version 0.45:</i> if a non-future result is returned it will be wrapped in a new immediate Future instance. This behaviour can be disabled by setting the &quot;PERL_FUTURE_STRICT&quot; environment variable to a true value at compiletime:</p>

<pre>   $ PERL_FUTURE_STRICT=1 perl ...
</pre>
<p>The combined future will then wait for the result of this second one. If the combinined future is cancelled, it will cancel either the first future or the second, depending whether the first had completed. If the code block throws an exception instead of returning a value, the sequence future will fail with that exception as its message and no further values.</p>
<p>Note that since the code is invoked in scalar context, you cannot directly return a list of values this way. Any list-valued results must be done by returning a &quot;Future&quot; instance.</p>

<pre>   sub {
      ...
      return Future-&gt;done( @results );
   }
</pre>
<p>As it is always a mistake to call these sequencing methods in void context and lose the reference to the returned future (because exception/error handling would be silently dropped), this method warns in void context.</p> <h3>then</h3>
<pre>   $future = $f1-&gt;then( \&amp;done_code );
</pre>
<p><i>Since version 0.13.</i></p>
<p>Returns a new sequencing &quot;Future&quot; that runs the code if the first succeeds. Once $f1 succeeds the code reference will be invoked and is passed the list of results. It should return a future, $f2. Once $f2 completes the sequence future will then be marked as complete with whatever result $f2 gave. If $f1 fails then the sequence future will immediately fail with the same failure and the code will not be invoked.</p>

<pre>   $f2 = $done_code-&gt;( @result );
</pre> <h3>else</h3>
<pre>   $future = $f1-&gt;else( \&amp;fail_code );
</pre>
<p><i>Since version 0.13.</i></p>
<p>Returns a new sequencing &quot;Future&quot; that runs the code if the first fails. Once $f1 fails the code reference will be invoked and is passed the failure and other details. It should return a future, $f2. Once $f2 completes the sequence future will then be marked as complete with whatever result $f2 gave. If $f1 succeeds then the sequence future will immediately succeed with the same result and the code will not be invoked.</p>

<pre>   $f2 = $fail_code-&gt;( $exception, $category, @details );
</pre> <h3>then <i>(2 arguments)</i></h3>
<pre>   $future = $f1-&gt;then( \&amp;done_code, \&amp;fail_code );
</pre>
<p>The &quot;then&quot; method can also be passed the $fail_code block as well, giving a combination of &quot;then&quot; and &quot;else&quot; behaviour.</p>
<p>This operation is similar to those provided by other future systems, such as Javascript's Q or Promises/A libraries.</p> <h3>catch</h3>
<pre>   $future = $f1-&gt;catch(
      name =&gt; \&amp;code,
      name =&gt; \&amp;code, ...
   );
</pre>
<p><i>Since version 0.33.</i></p>
<p>Returns a new sequencing &quot;Future&quot; that behaves like an &quot;else&quot; call which dispatches to a choice of several alternative handling functions depending on the kind of failure that occurred. If $f1 fails with a category name (i.e. the second argument to the &quot;fail&quot; call) which exactly matches one of the string names given, then the corresponding code is invoked, being passed the same arguments as a plain &quot;else&quot; call would take, and is expected to return a &quot;Future&quot; in the same way.</p>

<pre>   $f2 = $code-&gt;( $exception, $category, @details );
</pre>
<p>If $f1 does not fail, fails without a category name at all, or fails with a category name that does not match any given to the &quot;catch&quot; method, then the returned sequence future immediately completes with the same result, and no block of code is invoked.</p>
<p>If passed an odd-sized list, the final argument gives a function to invoke on failure if no other handler matches.</p>

<pre>   $future = $f1-&gt;catch(
      name =&gt; \&amp;code, ...
      \&amp;fail_code,
   );
</pre>
<p>This feature is currently still a work-in-progress. It currently can only cope with category names that are literal strings, which are all distinct. A later version may define other kinds of match (e.g. regexp), may specify some sort of ordering on the arguments, or any of several other semantic extensions. For more detail on the ongoing design, see &lt;https://rt.cpan.org/Ticket/Display.html?id=103545&gt;.</p> <h3>then <i>(multiple arguments)</i></h3>
<pre>   $future = $f1-&gt;then( \&amp;done_code, @catch_list, \&amp;fail_code );
</pre>
<p><i>Since version 0.33.</i></p>
<p>The &quot;then&quot; method can be passed an even-sized list inbetween the $done_code and the $fail_code, with the same meaning as the &quot;catch&quot; method.</p> <h3>transform</h3>
<pre>   $future = $f1-&gt;transform( %args );
</pre>
<p>Returns a new sequencing &quot;Future&quot; that wraps the one given as $f1. With no arguments this will be a trivial wrapper; $future will complete or fail when $f1 does, and $f1 will be cancelled when $future is.</p>
<p>By passing the following named arguments, the returned $future can be made to behave differently to $f1:</p>
<dl> 
<dt>done =&gt; CODE</dt> 
<dd>Provides a function to use to modify the result of a successful completion. When $f1 completes successfully, the result of its &quot;get&quot; method is passed into this function, and whatever it returns is passed to the &quot;done&quot; method of $future</dd> 
<dt>fail =&gt; CODE</dt> 
<dd>Provides a function to use to modify the result of a failure. When $f1 fails, the result of its &quot;failure&quot; method is passed into this function, and whatever it returns is passed to the &quot;fail&quot; method of $future.</dd>
</dl> <h3>then_with_f</h3>
<pre>   $future = $f1-&gt;then_with_f( ... );
</pre>
<p><i>Since version 0.21.</i></p>
<p>Returns a new sequencing &quot;Future&quot; that behaves like &quot;then&quot;, but also passes the original future, $f1, to any functions it invokes.</p>

<pre>   $f2 = $done_code-&gt;( $f1, @result );
   $f2 = $catch_code-&gt;( $f1, $category, @details );
   $f2 = $fail_code-&gt;( $f1, $category, @details );
</pre>
<p>This is useful for conditional execution cases where the code block may just return the same result of the original future. In this case it is more efficient to return the original future itself.</p> <h3>then_done</h3> <h3>then_fail</h3>
<pre>   $future = $f-&gt;then_done( @result );
   $future = $f-&gt;then_fail( $exception, $category, @details );
</pre>
<p><i>Since version 0.22.</i></p>
<p>Convenient shortcuts to returning an immediate future from a &quot;then&quot; block, when the result is already known.</p> <h3>else_with_f</h3>
<pre>   $future = $f1-&gt;else_with_f( \&amp;code );
</pre>
<p><i>Since version 0.21.</i></p>
<p>Returns a new sequencing &quot;Future&quot; that runs the code if the first fails. Identical to &quot;else&quot;, except that the code reference will be passed both the original future, $f1, and its exception and other details.</p>

<pre>   $f2 = $code-&gt;( $f1, $exception, $category, @details );
</pre>
<p>This is useful for conditional execution cases where the code block may just return the same result of the original future. In this case it is more efficient to return the original future itself.</p> <h3>else_done</h3> <h3>else_fail</h3>
<pre>   $future = $f-&gt;else_done( @result );
   $future = $f-&gt;else_fail( $exception, $category, @details );
</pre>
<p><i>Since version 0.22.</i></p>
<p>Convenient shortcuts to returning an immediate future from a &quot;else&quot; block, when the result is already known.</p> <h3>catch_with_f</h3>
<pre>   $future = $f1-&gt;catch_with_f( ... );
</pre>
<p><i>Since version 0.33.</i></p>
<p>Returns a new sequencing &quot;Future&quot; that behaves like &quot;catch&quot;, but also passes the original future, $f1, to any functions it invokes.</p> <h3>followed_by</h3>
<pre>   $future = $f1-&gt;followed_by( \&amp;code );
</pre>
<p>Returns a new sequencing &quot;Future&quot; that runs the code regardless of success or failure. Once $f1 is ready the code reference will be invoked and is passed one argument, $f1. It should return a future, $f2. Once $f2 completes the sequence future will then be marked as complete with whatever result $f2 gave.</p>

<pre>   $f2 = $code-&gt;( $f1 );
</pre> <h3>without_cancel</h3>
<pre>   $future = $f1-&gt;without_cancel;
</pre>
<p><i>Since version 0.30.</i></p>
<p>Returns a new sequencing &quot;Future&quot; that will complete with the success or failure of the original future, but if cancelled, will not cancel the original. This may be useful if the original future represents an operation that is being shared among multiple sequences; cancelling one should not prevent the others from running too.</p>
<p>Note that this only prevents cancel propagating from $future to $f1; if the original $f1 instance is cancelled then the returned $future will have to be cancelled too.</p>
<p>Also note that for the common case of using these with convergent futures such as &quot;needs_any&quot;, the &quot;also&quot; ability of version 0.51 may be a better solution.</p> <h3>retain</h3>
<pre>   $f = $f-&gt;retain;
</pre>
<p><i>Since version 0.36.</i></p>
<p>Creates a reference cycle which causes the future to remain in memory until it completes. Returns the invocant future.</p>
<p>In normal situations, a &quot;Future&quot; instance does not strongly hold a reference to other futures that it is feeding a result into, instead relying on that to be handled by application logic. This is normally fine because some part of the application will retain the top-level Future, which then strongly refers to each of its components down in a tree. However, certain design patterns, such as mixed Future-based and legacy callback-based API styles might end up creating Futures simply to attach callback functions to them. In that situation, without further attention, the Future may get lost due to having no strong references to it. Calling &quot;-&gt;retain&quot; on it creates such a reference which ensures it persists until it completes. For example:</p>

<pre>   Future-&gt;needs_all( $fA, $fB )
      -&gt;on_done( $on_done )
      -&gt;on_fail( $on_fail )
      -&gt;retain;
</pre> <h2>CONVERGENT FUTURES</h2>
<p>The following constructors all take a list of component futures, and return a new future whose readiness somehow depends on the readiness of those components. The first derived class component future will be used as the prototype for constructing the return value, so it respects subclassing correctly, or failing that a plain &quot;Future&quot;.</p>
<p>Except for &quot;wait_all&quot;, it is possible that the result of the convergent future is already determined by the completion of at least one component future while others remain pending. In this situation, any other components that are still pending will normally be cancelled. Also, if the convergent future itself is cancelled then all of its components will be cancelled.</p>
<p><i>Since version 0.51</i> it is possible to request that individual components not be cancelled in this manner. Any component future prefixed with the string &quot;also&quot; is not cancelled when the convergent is. This is somewhat equivalent to using &quot;without_cancel&quot;, but more performant as it does not have to create the intermediate future inbetween just for the purpose of ignoring a &quot;cancel&quot; method.</p>
<p>For example here, the futures $f3 and $f4 will not be cancelled, but the other three might be:</p>

<pre>   Future-&gt;needs_all(
      $f1,
      $f2,
      also =&gt; $f3,
      also =&gt; $f4,
      $f5,
   );
</pre>
<p>This makes it possible to observe futures in shared caches, or other situations where there may be multiple futures waiting for the result of a given initial component, but that component should not be cancelled just because any particular observer is stopped.</p>

<pre>   my $f = Future-&gt;wait_any(
      timeout_future( delay =&gt; 10 ),
      also =&gt; ( $cache{$key} //= get_key_async($key) ),
   );
   # if $f is cancelled now, its timeout is cancelled but the
   # (possibly-shared) future in the %cache hash is not.
</pre> <h3>wait_all</h3>
<pre>   $future = Future-&gt;wait_all( @subfutures );
</pre>
<p>Returns a new &quot;Future&quot; instance that will indicate it is ready once all of the sub future objects given to it indicate that they are ready, either by success, failure or cancellation. Its result will be a list of its component futures.</p>
<p>When given an empty list this constructor returns a new immediately-done future.</p>
<p>This constructor would primarily be used by users of asynchronous interfaces.</p> <h3>wait_any</h3>
<pre>   $future = Future-&gt;wait_any( @subfutures );
</pre>
<p>Returns a new &quot;Future&quot; instance that will indicate it is ready once any of the sub future objects given to it indicate that they are ready, either by success or failure. Any remaining component futures that are not yet ready will be cancelled. Its result will be the result of the first component future that was ready; either success or failure. Any component futures that are cancelled are ignored, apart from the final component left; at which point the result will be a failure.</p>
<p>When given an empty list this constructor returns an immediately-failed future.</p>
<p>This constructor would primarily be used by users of asynchronous interfaces.</p> <h3>needs_all</h3>
<pre>   $future = Future-&gt;needs_all( @subfutures );
</pre>
<p>Returns a new &quot;Future&quot; instance that will indicate it is ready once all of the sub future objects given to it indicate that they have completed successfully, or when any of them indicates that they have failed. If any sub future fails, then this will fail immediately, and the remaining subs not yet ready will be cancelled. Any component futures that are cancelled will cause an immediate failure of the result.</p>
<p>If successful, its result will be a concatenated list of the results of all its component futures, in corresponding order. If it fails, its failure will be that of the first component future that failed. To access each component future's results individually, use &quot;done_futures&quot;.</p>
<p>When given an empty list this constructor returns a new immediately-done future.</p>
<p>This constructor would primarily be used by users of asynchronous interfaces.</p> <h3>needs_any</h3>
<pre>   $future = Future-&gt;needs_any( @subfutures );
</pre>
<p>Returns a new &quot;Future&quot; instance that will indicate it is ready once any of the sub future objects given to it indicate that they have completed successfully, or when all of them indicate that they have failed. If any sub future succeeds, then this will succeed immediately, and the remaining subs not yet ready will be cancelled. Any component futures that are cancelled are ignored, apart from the final component left; at which point the result will be a failure.</p>
<p>If successful, its result will be that of the first component future that succeeded. If it fails, its failure will be that of the last component future to fail. To access the other failures, use &quot;failed_futures&quot;.</p>
<p>Normally when this future completes successfully, only one of its component futures will be done. If it is constructed with multiple that are already done however, then all of these will be returned from &quot;done_futures&quot;. Users should be careful to still check all the results from &quot;done_futures&quot; in that case.</p>
<p>When given an empty list this constructor returns an immediately-failed future.</p>
<p>This constructor would primarily be used by users of asynchronous interfaces.</p> <h2>METHODS ON CONVERGENT FUTURES</h2>
<p>The following methods apply to convergent (i.e. non-leaf) futures, to access the component futures stored by it.</p> <h3>pending_futures</h3>
<pre>   @f = $future-&gt;pending_futures;
</pre> <h3>ready_futures</h3>
<pre>   @f = $future-&gt;ready_futures;
</pre> <h3>done_futures</h3>
<pre>   @f = $future-&gt;done_futures;
</pre> <h3>failed_futures</h3>
<pre>   @f = $future-&gt;failed_futures;
</pre> <h3>cancelled_futures</h3>
<pre>   @f = $future-&gt;cancelled_futures;
</pre>
<p>Return a list of all the pending, ready, done, failed, or cancelled component futures. In scalar context, each will yield the number of such component futures.</p> <h2>SUBCLASSING METHODS</h2>
<p>These methods are not intended for end-users of &quot;Future&quot; instances, but instead provided for authors of classes that subclass from &quot;Future&quot; itself.</p> <h3>set_udata</h3>
<pre>   $future = $future-&gt;set_udata( $name, $value );
</pre>
<p><i>Since version 0.49</i></p>
<p>Stores a Perl value within the instance, under the given name. Subclasses can use this to store extra data that the implementation may require.</p>
<p>This is a safer version of attempting to use the $future instance itself as a hash reference.</p> <h3>udata</h3>
<pre>   $value = $future-&gt;udata( $name );
</pre>
<p><i>Since version 0.49</i></p>
<p>Returns a Perl value from the instance that was previously set with &quot;set_udata&quot;.</p> <h2>TRACING METHODS</h2> <h3>set_label</h3> <h3>label</h3>
<pre>   $future = $future-&gt;set_label( $label );
   $label = $future-&gt;label;
</pre>
<p><i>Since version 0.28.</i></p>
<p>Chaining mutator and accessor for the label of the &quot;Future&quot;. This should be a plain string value, whose value will be stored by the future instance for use in debugging messages or other tooling, or similar purposes.</p> <h3>btime</h3> <h3>rtime</h3>
<pre>   [ $sec, $usec ] = $future-&gt;btime;
   [ $sec, $usec ] = $future-&gt;rtime;
</pre>
<p><i>Since version 0.28.</i></p>
<p>Accessors that return the tracing timestamps from the instance. These give the time the instance was constructed (&quot;birth&quot; time, &quot;btime&quot;) and the time the result was determined (the &quot;ready&quot; time, &quot;rtime&quot;). Each result is returned as a two-element ARRAY ref, containing the epoch time in seconds and microseconds, as given by &quot;Time::HiRes::gettimeofday&quot;.</p>
<p>In order for these times to be captured, they have to be enabled by setting $Future::TIMES to a true value. This is initialised true at the time the module is loaded if either &quot;PERL_FUTURE_DEBUG&quot; or &quot;PERL_FUTURE_TIMES&quot; are set in the environment.</p> <h3>elapsed</h3>
<pre>   $sec = $future-&gt;elapsed;
</pre>
<p><i>Since version 0.28.</i></p>
<p>If both tracing timestamps are defined, returns the number of seconds of elapsed time between them as a floating-point number. If not, returns &quot;undef&quot;.</p> <h3>wrap_cb</h3>
<pre>   $cb = $future-&gt;wrap_cb( $operation_name, $cb );
</pre>
<p><i>Since version 0.31.</i></p>
<p><i>Note: This method is experimental and may be changed or removed in a later</i> <i>version.</i></p>
<p>This method is invoked internally by various methods that are about to save a callback CODE reference supplied by the user, to be invoked later. The default implementation simply returns the callback argument as-is; the method is provided to allow users to provide extra behaviour. This can be done by applying a method modifier of the &quot;around&quot; kind, so in effect add a chain of wrappers. Each wrapper can then perform its own wrapping logic of the callback. $operation_name is a string giving the reason for which the callback is being saved; currently one of &quot;on_ready&quot;, &quot;on_done&quot;, &quot;on_fail&quot; or &quot;sequence&quot;; the latter being used for all the sequence-returning methods.</p>
<p>This method is intentionally invoked only for CODE references that are being saved on a pending &quot;Future&quot; instance to be invoked at some later point. It does not run for callbacks to be invoked on an already-complete instance. This is for performance reasons, where the intended behaviour is that the wrapper can provide some amount of context save and restore, to return the operating environment for the callback back to what it was at the time it was saved.</p>
<p>For example, the following wrapper saves the value of a package variable at the time the callback was saved, and restores that value at invocation time later on. This could be useful for preserving context during logging in a Future-based program.</p>

<pre>   our $LOGGING_CTX;
   no warnings 'redefine';
   my $orig = Future-&gt;can( &quot;wrap_cb&quot; );
   *Future::wrap_cb = sub {
      my $cb = $orig-&gt;( @_ );
      my $saved_logging_ctx = $LOGGING_CTX;
      return sub {
         local $LOGGING_CTX = $saved_logging_ctx;
         $cb-&gt;( @_ );
      };
   };
</pre>
<p>At this point, any code deferred into a &quot;Future&quot; by any of its callbacks will observe the $LOGGING_CTX variable as having the value it held at the time the callback was saved, even if it is invoked later on when that value is different.</p>
<p>Remember when writing such a wrapper, that it still needs to invoke the previous version of the method, so that it plays nicely in combination with others (see the $orig-&gt;( @_ ) part).</p> <h2>EXAMPLES</h2>
<p>The following examples all demonstrate possible uses of a &quot;Future&quot; object to provide a fictional asynchronous API.</p>
<p>For more examples, comparing the use of &quot;Future&quot; with regular call/return style Perl code, see also Future::Phrasebook.</p> <h3>Providing Results</h3>
<p>By returning a new &quot;Future&quot; object each time the asynchronous function is called, it provides a placeholder for its eventual result, and a way to indicate when it is complete.</p>

<pre>   sub foperation
   {
      my %args = @_;
      my $future = Future-&gt;new;
      do_something_async(
         foo =&gt; $args{foo},
         on_done =&gt; sub { $future-&gt;done( @_ ); },
      );
      return $future;
   }
</pre>
<p>In most cases, the &quot;done&quot; method will simply be invoked with the entire result list as its arguments. In that case, it is convenient to use the curry module to form a &quot;CODE&quot; reference that would invoke the &quot;done&quot; method.</p>

<pre>    my $future = Future-&gt;new;
    do_something_async(
       foo =&gt; $args{foo},
       on_done =&gt; $future-&gt;curry::done,
    );
</pre>
<p>The caller may then use this future to wait for a result using the &quot;on_ready&quot; method, and obtain the result using &quot;get&quot;.</p>

<pre>   my $f = foperation( foo =&gt; &quot;something&quot; );
   $f-&gt;on_ready( sub {
      my $f = shift;
      say &quot;The operation returned: &quot;, $f-&gt;result;
   } );
</pre> <h3>Indicating Success or Failure</h3>
<p>Because the stored exception value of a failed future may not be false, the &quot;failure&quot; method can be used in a conditional statement to detect success or failure.</p>

<pre>   my $f = foperation( foo =&gt; &quot;something&quot; );
   $f-&gt;on_ready( sub {
      my $f = shift;
      if( not my $e = $f-&gt;failure ) {
         say &quot;The operation succeeded with: &quot;, $f-&gt;result;
      }
      else {
         say &quot;The operation failed with: &quot;, $e;
      }
   } );
</pre>
<p>By using &quot;not&quot; in the condition, the order of the &quot;if&quot; blocks can be arranged to put the successful case first, similar to a &quot;try&quot;/&quot;catch&quot; block.</p>
<p>Because the &quot;get&quot; method re-raises the passed exception if the future failed, it can be used to control a &quot;try&quot;/&quot;catch&quot; block directly. (This is sometimes called <i>Exception Hoisting</i>).</p>

<pre>   use Syntax::Keyword::Try;
   $f-&gt;on_ready( sub {
      my $f = shift;
      try {
         say &quot;The operation succeeded with: &quot;, $f-&gt;result;
      }
      catch {
         say &quot;The operation failed with: &quot;, $_;
      }
   } );
</pre>
<p>Even neater still may be the separate use of the &quot;on_done&quot; and &quot;on_fail&quot; methods.</p>

<pre>   $f-&gt;on_done( sub {
      my @result = @_;
      say &quot;The operation succeeded with: &quot;, @result;
   } );
   $f-&gt;on_fail( sub {
      my ( $failure ) = @_;
      say &quot;The operation failed with: $failure&quot;;
   } );
</pre> <h3>Immediate Futures</h3>
<p>Because the &quot;done&quot; method returns the future object itself, it can be used to generate a &quot;Future&quot; that is immediately ready with a result. This can also be used as a class method.</p>

<pre>   my $f = Future-&gt;done( $value );
</pre>
<p>Similarly, the &quot;fail&quot; and &quot;die&quot; methods can be used to generate a &quot;Future&quot; that is immediately failed.</p>

<pre>   my $f = Future-&gt;die( &quot;This is never going to work&quot; );
</pre>
<p>This could be considered similarly to a &quot;die&quot; call.</p>
<p>An &quot;eval{}&quot; block can be used to turn a &quot;Future&quot;-returning function that might throw an exception, into a &quot;Future&quot; that would indicate this failure.</p>

<pre>   my $f = eval { function() } || Future-&gt;fail( $@ );
</pre>
<p>This is neater handled by the &quot;call&quot; class method, which wraps the call in an &quot;eval{}&quot; block and tests the result:</p>

<pre>   my $f = Future-&gt;call( \&amp;function );
</pre> <h3>Sequencing</h3>
<p>The &quot;then&quot; method can be used to create simple chains of dependent tasks, each one executing and returning a &quot;Future&quot; when the previous operation succeeds.</p>

<pre>   my $f = do_first()
              -&gt;then( sub {
                 return do_second();
              })
              -&gt;then( sub {
                 return do_third();
              });
</pre>
<p>The result of the $f future itself will be the result of the future returned by the final function, if none of them failed. If any of them fails it will fail with the same failure. This can be considered similar to normal exception handling in synchronous code; the first time a function call throws an exception, the subsequent calls are not made.</p> <h3>Merging Control Flow</h3>
<p>A &quot;wait_all&quot; future may be used to resynchronise control flow, while waiting for multiple concurrent operations to finish.</p>

<pre>   my $f1 = foperation( foo =&gt; &quot;something&quot; );
   my $f2 = foperation( bar =&gt; &quot;something else&quot; );
   my $f = Future-&gt;wait_all( $f1, $f2 );
   $f-&gt;on_ready( sub {
      say &quot;Operations are ready:&quot;;
      say &quot;  foo: &quot;, $f1-&gt;result;
      say &quot;  bar: &quot;, $f2-&gt;result;
   } );
</pre>
<p>This provides an ability somewhat similar to CPS::kpar() or Async::MergePoint.</p> <h2>KNOWN ISSUES</h2> <h3>Cancellation of Non-Final Sequence Futures</h3>
<p>The behaviour of future cancellation still has some unanswered questions regarding how to handle the situation where a future is cancelled that has a sequence future constructed from it.</p>
<p>In particular, it is unclear in each of the following examples what the behaviour of $f2 should be, were $f1 to be cancelled:</p>

<pre>   $f2 = $f1-&gt;then( sub { ... } ); # plus related -&gt;then_with_f, ...
   $f2 = $f1-&gt;else( sub { ... } ); # plus related -&gt;else_with_f, ...
   $f2 = $f1-&gt;followed_by( sub { ... } );
</pre>
<p>In the &quot;then&quot;-style case it is likely that this situation should be treated as if $f1 had failed, perhaps with some special message. The &quot;else&quot;-style case is more complex, because it may be that the entire operation should still fail, or it may be that the cancellation of $f1 should again be treated simply as a special kind of failure, and the &quot;else&quot; logic run as normal.</p>
<p>To be specific; in each case it is unclear what happens if the first future is cancelled, while the second one is still waiting on it. The semantics for &quot;normal&quot; top-down cancellation of $f2 and how it affects $f1 are already clear and defined.</p> <h3>Cancellation of Divergent Flow</h3>
<p>A further complication of cancellation comes from the case where a given future is reused multiple times for multiple sequences or convergent trees.</p>
<p>In particular, it is in clear in each of the following examples what the behaviour of $f2 should be, were $f1 to be cancelled:</p>

<pre>   my $f_initial = Future-&gt;new; ...
   my $f1 = $f_initial-&gt;then( ... );
   my $f2 = $f_initial-&gt;then( ... );
   my $f1 = Future-&gt;needs_all( $f_initial );
   my $f2 = Future-&gt;needs_all( $f_initial );
</pre>
<p>The point of cancellation propagation is to trace backwards through stages of some larger sequence of operations that now no longer need to happen, because the final result is no longer required. But in each of these cases, just because $f1 has been cancelled, the initial future $f_initial is still required because there is another future ($f2) that will still require its result.</p>
<p>Initially it would appear that some kind of reference-counting mechanism could solve this question, though that itself is further complicated by the &quot;on_ready&quot; handler and its variants.</p>
<p>It may simply be that a comprehensive useful set of cancellation semantics can't be universally provided to cover all cases; and that some use-cases at least would require the application logic to give extra information to its &quot;Future&quot; objects on how they should wire up the cancel propagation logic.</p>
<p>Both of these cancellation issues are still under active design consideration; see the discussion on RT96685 for more information (&lt;https://rt.cpan.org/Ticket/Display.html?id=96685&gt;).</p> <h2>SEE ALSO</h2>
<ul> <li>Future::AsyncAwait - deferred subroutine syntax for futures <p>Provides a neat syntax extension for writing future-based code.</p> </li> <li>Future::IO - Future-returning IO methods <p>Provides methods similar to core IO functions, which yield results by Futures.</p> </li> <li>Promises - an implementation of the &quot;Promise/A+&quot; pattern for asynchronous programming <p>A different alternative implementation of a similar idea.</p> </li> <li>curry - Create automatic curried method call closures for any class or object</li> <li>&quot;The Past, The Present and The Future&quot; - slides from a talk given at the London Perl Workshop, 2012. <p>&lt;https://docs.google.com/presentation/d/1UkV5oLcTOOXBXPh8foyxko4PR28_zU_aVx6gBms7uoo/edit&gt;</p> </li> <li>&quot;Futures advent calendar 2013&quot; <p>&lt;http://leonerds-code.blogspot.co.uk/2013/12/futures-advent-day-1.html&gt;</p> </li> <li>&quot;Asynchronous Programming with Futures&quot; - YAPC::EU 2014 <p>&lt;https://www.youtube.com/watch?v=u9dZgFM6FtE&gt;</p> </li>
</ul> <h2>TODO</h2>
<dl> 
<dt>•</dt> 
<dd>Consider the ability to pass the constructor a &quot;block&quot; CODEref, instead of needing to use a subclass. This might simplify async/etc.. implementations, and allows the reuse of the idea of subclassing to extend the abilities of &quot;Future&quot; itself - for example to allow a kind of Future that can report incremental progress.</dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
