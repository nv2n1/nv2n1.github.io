---
title: "IO::Async::PID(3)"
name: "io-async-pid"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-async-pid/"
description: "\"IO::Async::PID\" – event callback on exit of a child process"
---

<p>&quot;IO::Async::PID&quot; – event callback on exit of a child process</p> <h2>SYNOPSIS</h2>
<pre><code>   use IO::Async::PID;
   use POSIX qw( WEXITSTATUS );
   use IO::Async::Loop;
   my $loop = IO::Async::Loop-&gt;new;
   my $kid = $loop-&gt;fork(
      code =&gt; sub {
         print "Child sleeping..\n";
         sleep 10;
         print "Child exiting\n";
         return 20;
      },
   );
   print "Child process $kid started\n";
   my $pid = IO::Async::PID-&gt;new(
      pid =&gt; $kid,
      on_exit =&gt; sub {
         my ( $self, $exitcode ) = @_;
         printf "Child process %d exited with status %d\n",
            $self-&gt;pid, WEXITSTATUS($exitcode);
      },
   );
   $loop-&gt;add( $pid );
   $loop-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>This subclass of IO::Async::Notifier invokes its callback when a process exits.</p>
<p>For most use cases, a IO::Async::Process object provides more control of setting up the process, connecting filehandles to it, sending data to and receiving data from it.</p> <h2>EVENTS</h2>
<p>The following events are invoked, either using subclass methods or CODE references in parameters:</p> <h3>on_exit $exitcode</h3>
<p>Invoked when the watched process exits.</p> <h2>PARAMETERS</h2>
<p>The following named parameters may be passed to &quot;new&quot; or &quot;configure&quot;:</p> <h3>pid =&gt; INT</h3>
<p>The process ID to watch. Must be given before the object has been added to the containing IO::Async::Loop object.</p> <h3>on_exit =&gt; CODE</h3>
<p>CODE reference for the &quot;on_exit&quot; event.</p>
<p>Once the &quot;on_exit&quot; continuation has been invoked, the &quot;IO::Async::PID&quot; object is removed from the containing IO::Async::Loop object.</p> <h2>METHODS</h2> <h3>pid</h3>
<pre>   $process_id = $pid-&gt;pid;
</pre>
<p>Returns the underlying process ID</p> <h3>kill</h3>
<pre>   $pid-&gt;kill( $signal );
</pre>
<p>Sends a signal to the process</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
