---
title: "IO::Async::Process(3)"
name: "io-async-process"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-async-process/"
description: "\"IO::Async::Process\" – start and manage a child process"
---

<p>&quot;IO::Async::Process&quot; – start and manage a child process</p> <h2>SYNOPSIS</h2>
<pre><code>   use IO::Async::Process;
   use IO::Async::Loop;
   my $loop = IO::Async::Loop-&gt;new;
   my $process = IO::Async::Process-&gt;new(
      command =&gt; [ "tr", "a-z", "n-za-m" ],
      stdin =&gt; {
         from =&gt; "hello world\n",
      },
      stdout =&gt; {
         on_read =&gt; sub {
            my ( $stream, $buffref ) = @_;
            while( $$buffref =~ s/^(.*)\n// ) {
               print "Rot13 of 'hello world' is '$1'\n";
            }
            return 0;
         },
      },
      on_finish =&gt; sub {
         $loop-&gt;stop;
      },
   );
   $loop-&gt;add( $process );
   $loop-&gt;run;</code></pre><p>Also accessible via the "open_process" in IO::Async::Loop method:</p><pre><code>   $loop-&gt;open_process(
      command =&gt; [ "/bin/ping", "-c4", "some.host" ],
      stdout =&gt; {
         on_read =&gt; sub {
            my ( $stream, $buffref, $eof ) = @_;
            while( $$buffref =~ s/^(.*)\n// ) {
               print "PING wrote: $1\n";
            }
            return 0;
         },
      },
      on_finish =&gt; sub {
         my $process = shift;
         my ( $exitcode ) = @_;
         my $status = ( $exitcode &gt;&gt; 8 );
         ...
      },
   );</code></pre><h2>DESCRIPTION</h2>
<p>This subclass of IO::Async::Notifier starts a child process, and invokes a callback when it exits. The child process can either execute a given block of code (via <a href="/docs/linux/man/2-fork/">fork</a>(2)), or a command.</p> <h2>EVENTS</h2>
<p>The following events are invoked, either using subclass methods or CODE references in parameters:</p> <h3>on_finish $exitcode</h3>
<p>Invoked after the process has exited by normal means (i.e. an <a href="/docs/linux/man/2-exit/">exit</a>(2) syscall from a process, or &quot;return&quot;ing from the code block), and has closed all its file descriptors.</p> <h3>on_exception $exception, $errno, $exitcode</h3>
<p>Invoked when the process exits by an exception from &quot;code&quot;, or by failing to exec(2) the given command. $errno will be a dualvar, containing both number and string values. After a successful exec() call, this condition can no longer happen.</p>
<p>Note that this has a different name and a different argument order from &quot;Loop-&gt;open_process&quot;'s &quot;on_error&quot;.</p>
<p>If this is not provided and the process exits with an exception, then &quot;on_finish&quot; is invoked instead, being passed just the exit code.</p>
<p>Since this is just the results of the underlying &quot;$loop-&gt;spawn_child&quot; &quot;on_exit&quot; handler in a different order it is possible that the $exception field will be an empty string. It will however always be defined. This can be used to distinguish the two cases:</p>

<pre>   on_exception =&gt; sub {
      my $self = shift;
      my ( $exception, $errno, $exitcode ) = @_;
      if( length $exception ) {
         print STDERR &quot;The process died with the exception $exception &quot; .
            &quot;(errno was $errno)\n&quot;;
      }
      elsif( ( my $status = W_EXITSTATUS($exitcode) ) == 255 ) {
         print STDERR &quot;The process failed to exec() - $errno\n&quot;;
      }
      else {
         print STDERR &quot;The process exited with exit status $status\n&quot;;
      }
   }
</pre> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $process = IO::Async::Process-&gt;new( %args );
</pre>
<p>Constructs a new &quot;IO::Async::Process&quot; object and returns it.</p>
<p>Once constructed, the &quot;Process&quot; will need to be added to the &quot;Loop&quot; before the child process is started.</p> <h2>PARAMETERS</h2>
<p>The following named parameters may be passed to &quot;new&quot; or &quot;configure&quot;:</p> <h3>on_finish =&gt; CODE</h3> <h3>on_exception =&gt; CODE</h3>
<p>CODE reference for the event handlers.</p>
<p>Once the &quot;on_finish&quot; continuation has been invoked, the &quot;IO::Async::Process&quot; object is removed from the containing IO::Async::Loop object.</p>
<p>The following parameters may be passed to &quot;new&quot;, or to &quot;configure&quot; before the process has been started (i.e. before it has been added to the &quot;Loop&quot;). Once the process is running these cannot be changed.</p> <h3>command =&gt; ARRAY or STRING</h3>
<p>Either a reference to an array containing the command and its arguments, or a plain string containing the command. This value is passed into perl's exec(2) function.</p> <h3>code =&gt; CODE</h3>
<p>A block of code to execute in the child process. It will be called in scalar context inside an &quot;eval&quot; block.</p> <h3>setup =&gt; ARRAY</h3>
<p>Optional reference to an array to pass to the underlying &quot;Loop&quot; &quot;spawn_child&quot; method.</p> <h3>fd<i>n</i> =&gt; HASH</h3>
<p>A hash describing how to set up file descriptor <i>n</i>. The hash may contain the following keys:</p>
<dl> 
<dt>via =&gt; STRING</dt> 
<dd>Configures how this file descriptor will be configured for the child process. Must be given one of the following mode names:</dd>
</dl> <dl> 
<dt>pipe_read</dt> 
<dd>The child will be given the writing end of a <a href="/docs/linux/man/2-pipe/">pipe</a>(2); the parent may read from the other.</dd> 
<dt>pipe_write</dt> 
<dd>The child will be given the reading end of a <a href="/docs/linux/man/2-pipe/">pipe</a>(2); the parent may write to the other. Since an EOF condition of this kind of handle cannot reliably be detected, &quot;on_finish&quot; will not wait for this type of pipe to be closed.</dd> 
<dt>pipe_rdwr</dt> 
<dd>Only valid on the &quot;stdio&quot; filehandle. The child will be given the reading end of one <a href="/docs/linux/man/2-pipe/">pipe</a>(2) on STDIN and the writing end of another on STDOUT. A single Stream object will be created in the parent configured for both filehandles.</dd> 
<dt>socketpair</dt> 
<dd>The child will be given one end of a <a href="/docs/linux/man/2-socketpair/">socketpair</a>(2); the parent will be given the other. The family of this socket may be given by the extra key called &quot;family&quot;; defaulting to &quot;unix&quot;. The socktype of this socket may be given by the extra key called &quot;socktype&quot;; defaulting to &quot;stream&quot;. If the type is not &quot;SOCK_STREAM&quot; then a IO::Async::Socket object will be constructed for the parent side of the handle, rather than IO::Async::Stream.</dd>
</dl> <p>Once the filehandle is set up, the &quot;fd&quot; method (or its shortcuts of &quot;stdin&quot;, &quot;stdout&quot; or &quot;stderr&quot;) may be used to access the IO::Async::Handle-subclassed object wrapped around it.</p>
<p>The value of this argument is implied by any of the following alternatives.</p> <dl> 
<dt>on_read =&gt; CODE</dt> 
<dd>The child will be given the writing end of a pipe. The reading end will be wrapped by an IO::Async::Stream using this &quot;on_read&quot; callback function.</dd> 
<dt>into =&gt; SCALAR</dt> 
<dd>The child will be given the writing end of a pipe. The referenced scalar will be filled by data read from the child process. This data may not be available until the pipe has been closed by the child.</dd> 
<dt>from =&gt; STRING</dt> 
<dd>The child will be given the reading end of a pipe. The string given by the &quot;from&quot; parameter will be written to the child. When all of the data has been written the pipe will be closed.</dd> 
<dt>prefork =&gt; CODE</dt> 
<dd>Only valid for handles with a &quot;via&quot; of &quot;socketpair&quot;. The code block runs after the <a href="/docs/linux/man/2-socketpair/">socketpair</a>(2) is created, but before the child is forked. This is handy for when you adjust both ends of the created socket (for example, to use <a href="/docs/linux/man/3-setsockopt/">setsockopt</a>(3)) from the controlling parent, before the child code runs. The arguments passed in are the IO::Socket objects for the parent and child ends of the socket.  <pre>   $prefork-&gt;( $localfd, $childfd );
    </pre> </dd>
</dl> <h3>stdin =&gt; ...</h3> <h3>stdout =&gt; ...</h3> <h3>stderr =&gt; ...</h3>
<p>Shortcuts for &quot;fd0&quot;, &quot;fd1&quot; and &quot;fd2&quot; respectively.</p> <h3>stdio =&gt; ...</h3>
<p>Special filehandle to affect STDIN and STDOUT at the same time. This filehandle supports being configured for both reading and writing at the same time.</p> <h2>METHODS</h2> <h3>finish_future</h3>
<pre>   $f = $process-&gt;finish_future;
</pre>
<p><i>Since version 0.75.</i></p>
<p>Returns a Future that completes when the process finishes. It will yield the exit code from the process.</p> <h3>pid</h3>
<pre>   $pid = $process-&gt;pid;
</pre>
<p>Returns the process ID of the process, if it has been started, or &quot;undef&quot; if not. Its value is preserved after the process exits, so it may be inspected during the &quot;on_finish&quot; or &quot;on_exception&quot; events.</p> <h3>kill</h3>
<pre>   $process-&gt;kill( $signal );
</pre>
<p>Sends a signal to the process</p> <h3>is_running</h3>
<pre>   $running = $process-&gt;is_running;
</pre>
<p>Returns true if the Process has been started, and has not yet finished.</p> <h3>is_exited</h3>
<pre>   $exited = $process-&gt;is_exited;
</pre>
<p>Returns true if the Process has finished running, and finished due to normal <a href="/docs/linux/man/2-exit/">exit</a>(2).</p> <h3>exitstatus</h3>
<pre>   $status = $process-&gt;exitstatus;
</pre>
<p>If the process exited due to normal <a href="/docs/linux/man/2-exit/">exit</a>(2), returns the value that was passed to <a href="/docs/linux/man/2-exit/">exit</a>(2). Otherwise, returns &quot;undef&quot;.</p> <h3>exception</h3>
<pre>   $exception = $process-&gt;exception;
</pre>
<p>If the process exited due to an exception, returns the exception that was thrown. Otherwise, returns &quot;undef&quot;.</p> <h3>errno</h3>
<pre>   $errno = $process-&gt;errno;
</pre>
<p>If the process exited due to an exception, returns the numerical value of $! at the time the exception was thrown. Otherwise, returns &quot;undef&quot;.</p> <h3>errstr</h3>
<pre>   $errstr = $process-&gt;errstr;
</pre>
<p>If the process exited due to an exception, returns the string value of $! at the time the exception was thrown. Otherwise, returns &quot;undef&quot;.</p> <h3>fd</h3>
<pre>   $stream = $process-&gt;fd( $fd );
</pre>
<p>Returns the IO::Async::Stream or IO::Async::Socket associated with the given FD number. This must have been set up by a &quot;configure&quot; argument prior to adding the &quot;Process&quot; object to the &quot;Loop&quot;.</p>
<p>The returned object have its read or write handle set to the other end of a pipe or socket connected to that FD number in the child process. Typically, this will be used to call the &quot;write&quot; method on, to write more data into the child, or to set an &quot;on_read&quot; handler to read data out of the child.</p>
<p>The &quot;on_closed&quot; event for these streams must not be changed, or it will break the close detection used by the &quot;Process&quot; object and the &quot;on_finish&quot; event will not be invoked.</p> <h3>stdin</h3> <h3>stdout</h3> <h3>stderr</h3> <h3>stdio</h3>
<pre>   $stream = $process-&gt;stdin;
   $stream = $process-&gt;stdout;
   $stream = $process-&gt;stderr;
   $stream = $process-&gt;stdio;
</pre>
<p>Shortcuts for calling &quot;fd&quot; with 0, 1, 2 or &quot;io&quot; respectively, to obtain the IO::Async::Stream representing the standard input, output, error, or combined input/output streams of the child process.</p> <h2>EXAMPLES</h2> <h3>Capturing the STDOUT stream of a process</h3>
<p>By configuring the &quot;stdout&quot; filehandle of the process using the &quot;into&quot; key, data written by the process can be captured.</p>

<pre>   my $stdout;
   my $process = IO::Async::Process-&gt;new(
      command =&gt; [ &quot;writing-program&quot;, &quot;arguments&quot; ],
      stdout =&gt; { into =&gt; \$stdout },
      on_finish =&gt; sub {
         my $process = shift;
         my ( $exitcode ) = @_;
         print &quot;Process has exited with code $exitcode, and wrote:\n&quot;;
         print $stdout;
      }
   );
   $loop-&gt;add( $process );
</pre>
<p>Note that until &quot;on_finish&quot; is invoked, no guarantees are made about how much of the data actually written by the process is yet in the $stdout scalar.</p>
<p>See also the &quot;run_child&quot; method of IO::Async::Loop.</p>
<p>To handle data more interactively as it arrives, the &quot;on_read&quot; key can instead be used, to provide a callback function to invoke whenever more data is available from the process.</p>

<pre>   my $process = IO::Async::Process-&gt;new(
      command =&gt; [ &quot;writing-program&quot;, &quot;arguments&quot; ],
      stdout =&gt; {
         on_read =&gt; sub {
            my ( $stream, $buffref ) = @_;
            while( $$buffref =~ s/^(.*)\n// ) {
               print &quot;The process wrote a line: $1\n&quot;;
            }
            return 0;
         },
      },
      on_finish =&gt; sub {
         print &quot;The process has finished\n&quot;;
      }
   );
   $loop-&gt;add( $process );
</pre>
<p>If the code to handle data read from the process isn't available yet when the object is constructed, it can be supplied later by using the &quot;configure&quot; method on the &quot;stdout&quot; filestream at some point before it gets added to the Loop. In this case, &quot;stdin&quot; should be configured using &quot;pipe_read&quot; in the &quot;via&quot; key.</p>

<pre>   my $process = IO::Async::Process-&gt;new(
      command =&gt; [ &quot;writing-program&quot;, &quot;arguments&quot; ],
      stdout =&gt; { via =&gt; &quot;pipe_read&quot; },
      on_finish =&gt; sub {
         print &quot;The process has finished\n&quot;;
      }
   );
   $process-&gt;stdout-&gt;configure(
      on_read =&gt; sub {
         my ( $stream, $buffref ) = @_;
         while( $$buffref =~ s/^(.*)\n// ) {
            print &quot;The process wrote a line: $1\n&quot;;
         }
         return 0;
      },
   );
   $loop-&gt;add( $process );
</pre> <h3>Sending data to STDIN of a process</h3>
<p>By configuring the &quot;stdin&quot; filehandle of the process using the &quot;from&quot; key, data can be written into the &quot;STDIN&quot; stream of the process.</p>

<pre>   my $process = IO::Async::Process-&gt;new(
      command =&gt; [ &quot;reading-program&quot;, &quot;arguments&quot; ],
      stdin =&gt; { from =&gt; &quot;Here is the data to send\n&quot; },
      on_finish =&gt; sub { 
         print &quot;The process has finished\n&quot;;
      }
   );
   $loop-&gt;add( $process );
</pre>
<p>The data in this scalar will be written until it is all consumed, then the handle will be closed. This may be useful if the program waits for EOF on &quot;STDIN&quot; before it exits.</p>
<p>To have the ability to write more data into the process once it has started. the &quot;write&quot; method on the &quot;stdin&quot; stream can be used, when it is configured using the &quot;pipe_write&quot; value for &quot;via&quot;:</p>

<pre>   my $process = IO::Async::Process-&gt;new(
      command =&gt; [ &quot;reading-program&quot;, &quot;arguments&quot; ],
      stdin =&gt; { via =&gt; &quot;pipe_write&quot; },
      on_finish =&gt; sub { 
         print &quot;The process has finished\n&quot;;
      }
   );
   $loop-&gt;add( $process );
   $process-&gt;stdin-&gt;write( &quot;Here is some more data\n&quot; );
</pre> <h3>Setting socket options</h3>
<p>By using the &quot;prefork&quot; code block you can change the socket receive buffer size at both ends of the socket before the child is forked (at which point it would be too late for the parent to be able to change the child end of the socket).</p>

<pre>   use Socket qw( SOL_SOCKET SO_RCVBUF );
   my $process = IO::Async::Process-&gt;new(
      command =&gt; [ &quot;command-to-read-from-and-write-to&quot;, &quot;arguments&quot; ],
      stdio =&gt; {
         via =&gt; &quot;socketpair&quot;,
         prefork =&gt; sub {
            my ( $parentfd, $childfd ) = @_;
            # Set parent end of socket receive buffer to 3 MB
            $parentfd-&gt;setsockopt(SOL_SOCKET, SO_RCVBUF, 3 * 1024 * 1024);
            # Set child end of socket receive buffer to 3 MB
            $childfd -&gt;setsockopt(SOL_SOCKET, SO_RCVBUF, 3 * 1024 * 1024);
         },
      },
   );
   $loop-&gt;add( $process );
</pre> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
