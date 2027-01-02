---
title: "IO::Async::Function(3)"
name: "io-async-function"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-async-function/"
description: "\"IO::Async::Function\" – call a function asynchronously"
---

<p>&quot;IO::Async::Function&quot; – call a function asynchronously</p> <h2>SYNOPSIS</h2>
<pre><code>   use Future::AsyncAwait;
   use IO::Async::Function;
   use IO::Async::Loop;
   my $loop = IO::Async::Loop-&gt;new;
   my $function = IO::Async::Function-&gt;new(
      code =&gt; sub {
         my ( $number ) = @_;
         return is_prime( $number );
      },
   );
   $loop-&gt;add( $function );
   my $isprime = await $function-&gt;call(
      args =&gt; [ 123454321 ],
   );
   print "123454321 " . ( $isprime ? "is" : "is not" ) . " a prime number\n";</code></pre><h2>DESCRIPTION</h2>
<p>This subclass of IO::Async::Notifier wraps a function body in a collection of worker processes, to allow it to execute independently of the main process. The object acts as a proxy to the function, allowing invocations to be made by passing in arguments, and invoking a continuation in the main process when the function returns.</p>
<p>The object represents the function code itself, rather than one specific invocation of it. It can be called multiple times, by the &quot;call&quot; method. Multiple outstanding invocations can be called; they will be dispatched in the order they were queued. If only one worker process is used then results will be returned in the order they were called. If multiple are used, then each request will be sent in the order called, but timing differences between each worker may mean results are returned in a different order.</p>
<p>Since the code block will be called multiple times within the same child process, it must take care not to modify any of its state that might affect subsequent calls. Since it executes in a child process, it cannot make any modifications to the state of the parent program. Therefore, all the data required to perform its task must be represented in the call arguments, and all of the result must be represented in the return values.</p>
<p>The Function object is implemented using an IO::Async::Routine with two IO::Async::Channel objects to pass calls into and results out from it.</p>
<p>The IO::Async framework generally provides mechanisms for multiplexing IO tasks between different handles, so there aren't many occasions when such an asynchronous function is necessary. Two cases where this does become useful are:</p>
<dl> 
<dt>1.</dt> 
<dd>When a large amount of computationally-intensive work needs to be performed (for example, the &quot;is_prime&quot; test in the example in the &quot;SYNOPSIS&quot;).</dd> 
<dt>2.</dt> 
<dd>When a blocking OS syscall or library-level function needs to be called, and no nonblocking or asynchronous version is supplied. This is used by IO::Async::Resolver.</dd>
</dl>
<p>This object is ideal for representing &quot;pure&quot; functions; that is, blocks of code which have no stateful effect on the process, and whose result depends only on the arguments passed in. For a more general co-routine ability, see also IO::Async::Routine.</p> <h2>PARAMETERS</h2>
<p>The following named parameters may be passed to &quot;new&quot; or &quot;configure&quot;:</p> <h3>code =&gt; CODE</h3>
<p>The body of the function to execute.</p>

<pre>   @result = $code-&gt;( @args );
</pre> <h3>init_code =&gt; CODE</h3>
<p>Optional. If defined, this is invoked exactly once in every child process or thread, after it is created, but before the first invocation of the function body itself.</p>

<pre>   $init_code-&gt;();
</pre> <h3>module =&gt; STRING</h3> <h3>func =&gt; STRING</h3>
<p><i>Since version 0.79.</i></p>
<p>An alternative to the &quot;code&quot; argument, which names a module to load and a function to call within it. &quot;module&quot; should give a perl module name (i.e. &quot;Some::Name&quot;, not a filename like <i>Some/Name.pm</i>), and &quot;func&quot; should give the basename of a function within that module (i.e. without the module name prefixed). It will be invoked, without extra arguments, as the main code body of the object.</p>
<p>The task of loading this module and resolving the resulting function from it is only performed on the remote worker side, so the controlling process will not need to actually load the module.</p> <h3>init_func =&gt; STRING or ARRAY [ STRING, ... ]</h3>
<p>Optional addition to the &quot;module&quot; and &quot;func&quot; alternatives. Names a function within the module to call each time a new worker is created.</p>
<p>If this value is an array reference, its first element must be a string giving the name of the function; the remaining values are passed to that function as arguments.</p> <h3>model =&gt; &quot;fork&quot; | &quot;thread&quot; | &quot;spawn&quot;</h3>
<p>Optional. Requests a specific IO::Async::Routine model. If not supplied, leaves the default choice up to Routine.</p> <h3>min_workers =&gt; INT</h3> <h3>max_workers =&gt; INT</h3>
<p>The lower and upper bounds of worker processes to try to keep running. The actual number running at any time will be kept somewhere between these bounds according to load.</p> <h3>max_worker_calls =&gt; INT</h3>
<p>Optional. If provided, stop a worker process after it has processed this number of calls. (New workers may be started to replace stopped ones, within the bounds given above).</p> <h3>idle_timeout =&gt; NUM</h3>
<p>Optional. If provided, idle worker processes will be shut down after this amount of time, if there are more than &quot;min_workers&quot; of them.</p> <h3>exit_on_die =&gt; BOOL</h3>
<p>Optional boolean, controls what happens after the &quot;code&quot; throws an exception. If missing or false, the worker will continue running to process more requests. If true, the worker will be shut down. A new worker might be constructed by the &quot;call&quot; method to replace it, if necessary.</p> <h3>setup =&gt; ARRAY</h3>
<p>Optional array reference. Specifies the &quot;setup&quot; key to pass to the underlying IO::Async::Process when setting up new worker processes.</p> <h2>METHODS</h2>
<p>The following methods documented in &quot;await&quot; expressions return Future instances.</p> <h3>start</h3>
<pre>   $function-&gt;start;
</pre>
<p>Start the worker processes</p> <h3>stop</h3>
<pre>   $function-&gt;stop;
</pre>
<p>Stop the worker processes</p>

<pre>   $f = $function-&gt;stop;
</pre>
<p><i>Since version 0.75.</i></p>
<p>If called in non-void context, returns a IO::Async::Future instance that will complete once every worker process has stopped and exited. This may be useful for waiting until all of the processes are waited on, or other edge-cases, but is not otherwise particularly useful.</p> <h3>restart</h3>
<pre>   $function-&gt;restart;
</pre>
<p>Gracefully stop and restart all the worker processes.</p> <h3>call</h3>
<pre>   @result = await $function-&gt;call( %params );
</pre>
<p>Schedules an invocation of the contained function to be executed on one of the worker processes. If a non-busy worker is available now, it will be called immediately. If not, it will be queued and sent to the next free worker that becomes available.</p>
<p>The request will already have been serialised by the marshaller, so it will be safe to modify any referenced data structures in the arguments after this call returns.</p>
<p>The %params hash takes the following keys:</p>
<dl> 
<dt>args =&gt; ARRAY</dt> 
<dd>A reference to the array of arguments to pass to the code.</dd> 
<dt>priority =&gt; NUM</dt> 
<dd>Optional. Defines the sorting order when no workers are available and calls must be queued for later. A default of zero will apply if not provided. <p>Higher values cause the call to be considered more important, and will be placed earlier in the queue than calls with a smaller value. Calls of equal priority are still handled in FIFO order.</p> </dd>
</dl>
<p>If the function body returns normally the list of results are provided as the (successful) result of returned future. If the function throws an exception this results in a failed future. In the special case that the exception is in fact an unblessed &quot;ARRAY&quot; reference, this array is unpacked and used as-is for the &quot;fail&quot; result. If the exception is not such a reference, it is used as the first argument to &quot;fail&quot;, in the category of &quot;error&quot;.</p>

<pre>   $f-&gt;done( @result );
   $f-&gt;fail( @{ $exception } );
   $f-&gt;fail( $exception, error =&gt; );
</pre> <h3>call (void)</h3>
<pre>   $function-&gt;call( %params );
</pre>
<p>When not returning a future, the &quot;on_result&quot;, &quot;on_return&quot; and &quot;on_error&quot; arguments give continuations to handle successful results or failure.</p>
<dl> 
<dt>on_result =&gt; CODE</dt> 
<dd>A continuation that is invoked when the code has been executed. If the code returned normally, it is called as:  <pre>   $on_result-&gt;( 'return', @values )
    </pre> <p>If the code threw an exception, or some other error occurred such as a closed connection or the process died, it is called as:</p>  <pre>   $on_result-&gt;( 'error', $exception_name )
    </pre> </dd> 
<dt>on_return =&gt; CODE and on_error =&gt; CODE</dt> 
<dd>An alternative to &quot;on_result&quot;. Two continuations to use in either of the circumstances given above. They will be called directly, without the leading 'return' or 'error' value.</dd>
</dl> <h3>workers</h3>
<pre>   $count = $function-&gt;workers;
</pre>
<p>Returns the total number of worker processes available</p> <h3>workers_busy</h3>
<pre>   $count = $function-&gt;workers_busy;
</pre>
<p>Returns the number of worker processes that are currently busy</p> <h3>workers_idle</h3>
<pre>   $count = $function-&gt;workers_idle;
</pre>
<p>Returns the number of worker processes that are currently idle</p> <h2>EXAMPLES</h2> <h3>Extended Error Information on Failure</h3>
<p>The array-unpacking form of exception indiciation allows the function body to more precicely control the resulting failure from the &quot;call&quot; future.</p>

<pre>   my $divider = IO::Async::Function-&gt;new(
      code =&gt; sub {
         my ( $numerator, $divisor ) = @_;
         $divisor == 0 and
            die [ &quot;Cannot divide by zero&quot;, div_zero =&gt; $numerator, $divisor ];
         return $numerator / $divisor;
      }
   );
</pre> <h2>NOTES</h2>
<p>For the record, 123454321 is 11111 * 11111, a square number, and therefore not prime.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
