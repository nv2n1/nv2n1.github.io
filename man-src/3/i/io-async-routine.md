---
title: "IO::Async::Routine(3)"
name: "io-async-routine"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-async-routine/"
description: "\"IO::Async::Routine\" – execute code in an independent sub-process or thread"
---

<p>&quot;IO::Async::Routine&quot; – execute code in an independent sub-process or thread</p> <h2>SYNOPSIS</h2>
<pre><code>   use IO::Async::Routine;
   use IO::Async::Channel;
   use IO::Async::Loop;
   my $loop = IO::Async::Loop-&gt;new;
   my $nums_ch = IO::Async::Channel-&gt;new;
   my $ret_ch  = IO::Async::Channel-&gt;new;
   my $routine = IO::Async::Routine-&gt;new(
      channels_in  =&gt; [ $nums_ch ],
      channels_out =&gt; [ $ret_ch ],
      code =&gt; sub {
         my @nums = @{ $nums_ch-&gt;recv };
         my $ret = 0; $ret += $_ for @nums;
         # Can only send references
         $ret_ch-&gt;send( \$ret );
      },
      on_finish =&gt; sub {
         say "The routine aborted early - $_[-1]";
         $loop-&gt;stop;
      },
   );
   $loop-&gt;add( $routine );
   $nums_ch-&gt;send( [ 10, 20, 30 ] );
   $ret_ch-&gt;recv(
      on_recv =&gt; sub {
         my ( $ch, $totalref ) = @_;
         say "The total of 10, 20, 30 is: $$totalref";
         $loop-&gt;stop;
      }
   );
   $loop-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>This IO::Async::Notifier contains a body of code and executes it in a sub-process or thread, allowing it to act independently of the main program. Once set up, all communication with the code happens by values passed into or out of the Routine via IO::Async::Channel objects.</p>
<p>The code contained within the Routine is free to make blocking calls without stalling the rest of the program. This makes it useful for using existing code which has no option not to block within an IO::Async-based program.</p>
<p>To create asynchronous wrappers of functions that return a value based only on their arguments, and do not generally maintain state within the process it may be more convenient to use an IO::Async::Function instead, which uses an &quot;IO::Async::Routine&quot; to contain the body of the function and manages the Channels itself.</p> <h3>Models</h3>
<p>A choice of detachment model is available. Each has various advantages and disadvantages. Not all of them may be available on a particular system.</p>
<p><i>The </i><i>&quot;fork&quot;</i><i> model</i></p>
<p>The code in this model runs within its own process, created by calling fork() from the main process. It is isolated from the rest of the program in terms of memory, CPU time, and other resources. Because it is started using fork(), the initial process state is a clone of the main process.</p>
<p>This model performs well on UNIX-like operating systems which possess a true native fork() system call, but is not available on &quot;MSWin32&quot; for example, because the operating system does not provide full fork-like semantics.</p>
<p><i>The </i><i>&quot;thread&quot;</i><i> model</i></p>
<p>The code in this model runs inside a separate thread within the main process. It therefore shares memory and other resources such as open filehandles with the main thread. As with the &quot;fork&quot; model, the initial thread state is cloned from the main controlling thread.</p>
<p>This model is only available on perls built to support threading.</p>
<p><i>The </i><i>&quot;spawn&quot;</i><i> model</i></p>
<p><i>Since version 0.79.</i></p>
<p>The code in this model runs within its own freshly-created process running another copy of the perl interpreter. Similar to the &quot;fork&quot; model it therefore has its own memory, CPU time, and other resources. However, since it is started freshly rather than by cloning the main process, it starts up in a clean state, without any shared resources from its parent.</p>
<p>Since this model creates a new fresh process rather than sharing existing state, it cannot use the &quot;code&quot; argument to specify the routine body; it must instead use only the &quot;module&quot; and &quot;func&quot; arguments.</p>
<p>In the current implementation this model requires exactly one input channel and exactly one output channel; both must be present, and there cannot be more than one of either.</p> <h2>EVENTS</h2> <h3>on_finish $exitcode</h3>
<p>For fork()-based Routines, this is invoked after the process has exited and is passed the raw exitcode status.</p> <h3>on_finish $type, @result</h3>
<p>For thread-based Routines, this is invoked after the thread has returned from its code block and is passed the &quot;on_joined&quot; result.</p>
<p>As the behaviour of these events differs per model, it may be more convenient to use &quot;on_return&quot; and &quot;on_die&quot; instead.</p> <h3>on_return $result</h3>
<p>Invoked if the code block returns normally. Note that fork()-based Routines can only transport an integer result between 0 and 255, as this is the actual exit() value.</p> <h3>on_die $exception</h3>
<p>Invoked if the code block fails with an exception.</p> <h2>PARAMETERS</h2>
<p>The following named parameters may be passed to &quot;new&quot; or &quot;configure&quot;:</p> <h3>model =&gt; &quot;fork&quot; | &quot;thread&quot; | &quot;spawn&quot;</h3>
<p>Optional. Defines how the routine will detach itself from the main process. See the &quot;Models&quot; section above for more detail.</p>
<p>If the model is not specified, the environment variable &quot;IO_ASYNC_ROUTINE_MODEL&quot; is used to pick a default. If that isn't defined, &quot;fork&quot; is preferred if it is available, otherwise &quot;thread&quot;.</p> <h3>channels_in =&gt; ARRAY of IO::Async::Channel</h3>
<p>ARRAY reference of IO::Async::Channel objects to set up for passing values in to the Routine.</p> <h3>channels_out =&gt; ARRAY of IO::Async::Channel</h3>
<p>ARRAY reference of IO::Async::Channel objects to set up for passing values out of the Routine.</p> <h3>code =&gt; CODE</h3>
<p>CODE reference to the body of the Routine, to execute once the channels are set up.</p>
<p>When using the &quot;spawn&quot; model, this is not permitted; you must use &quot;module&quot; and &quot;func&quot; instead.</p> <h3>module =&gt; STRING</h3> <h3>func =&gt; STRING</h3>
<p><i>Since version 0.79.</i></p>
<p>An alternative to the &quot;code&quot; argument, which names a module to load and a function to call within it. &quot;module&quot; should give a perl module name (i.e. &quot;Some::Name&quot;, not a filename like <i>Some/Name.pm</i>), and &quot;func&quot; should give the basename of a function within that module (i.e. without the module name prefixed). It will be invoked as the main code body of the object, and passed in a list of all the channels; first the input ones then the output ones.</p>

<pre>   module::func( @channels_in, @channels_out );
</pre> <h3>setup =&gt; ARRAY</h3>
<p>Optional. For fork()-based Routines, gives a reference to an array to pass to the underlying &quot;Loop&quot; &quot;fork_child&quot; method. Ignored for thread-based Routines.</p> <h2>METHODS</h2> <h3>id</h3>
<pre>   $id = $routine-&gt;id;
</pre>
<p>Returns an ID string that uniquely identifies the Routine out of all the currently-running ones. (The ID of already-exited Routines may be reused, however.)</p> <h3>model</h3>
<pre>   $model = $routine-&gt;model;
</pre>
<p>Returns the detachment model in use by the Routine.</p> <h3>kill</h3>
<pre>   $routine-&gt;kill( $signal );
</pre>
<p>Sends the specified signal to the routine code. This is either implemented by CORE::kill() or &quot;threads::kill&quot; as required. Note that in the thread case this has the usual limits of signal delivery to threads; namely, that it works at the Perl interpreter level, and cannot actually interrupt blocking system calls.</p> <h3>result_future</h3>
<pre>   $f = $routine-&gt;result_future;
</pre>
<p><i>Since version 0.75.</i></p>
<p>Returns a new &quot;IO::Async::Future&quot; which will complete with the eventual return value or exception when the routine finishes.</p>
<p>If the routine finishes with a successful result then this will be the &quot;done&quot; result of the future. If the routine fails with an exception then this will be the &quot;fail&quot; result.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
