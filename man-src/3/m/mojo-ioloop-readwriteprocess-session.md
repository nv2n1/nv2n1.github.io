---
title: "Mojo::IOLoop::ReadWriteProcess::Session(3)"
name: "mojo-ioloop-readwriteprocess-session"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-ioloop-readwriteprocess-session/"
description: "Mojo::IOLoop::ReadWriteProcess::Session – Session manager for handling child processes."
---

<p>Mojo::IOLoop::ReadWriteProcess::Session – Session manager for handling child processes.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Mojo::IOLoop::ReadWriteProcess::Session;
    use Mojo::IOLoop::ReadWriteProcess qw(process);
    my $session = process()-&gt;session; # or Mojo::IOLoop::ReadWriteProcess::Session-&gt;singleton
    $session-&gt;enable; # Modifies your SIG_CHLD
    $session-&gt;on(collected =&gt; sub { warn "Process ".(shift-&gt;pid)." collected! "});
    $session-&gt;on(collected_orphan =&gt; sub { warn "Orphan process collected! "});
    $session-&gt;enable_subreaper(); # Mark the current process as subreaper
    $session-&gt;disable_subreaper(); # Disable subreaper
    $session-&gt;reset(); # Resets events and clear the process tables
    $session-&gt;clean(); # Stop all processes that result as running and reset</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::IOLoop::ReadWriteProcess::Session is a session manager for the collected processes</p> <h2>EVENTS</h2>
<p>Mojo::IOLoop::ReadWriteProcess::Session inherits all events from Mojo::EventEmitter and can emit the following new ones.</p> <h3>SIG_CHLD</h3>
<pre> $session-&gt;on(SIG_CHLD =&gt; sub {
   my ($self) = @_;
   ...
 });
</pre>
<p>Emitted when we receive SIG_CHLD.</p> <h3>collected</h3>
<pre>    $session-&gt;on(collected =&gt; sub {
      my ($self, $process) = @_;
      ...
    });
</pre>
<p>Emitted when child process is collected and it's return status is available.</p> <h3>protect</h3>
<pre>    $session-&gt;on(protect =&gt; sub {
      my ($self, $detail) = @_;
      my ($cb, $signal) = @$detail;
      ...
    });
</pre>
<p>Emitted when protected callbacks are fired.</p> <h3>collected_orphan</h3>
<pre>    $session-&gt;on(collected_orphan =&gt; sub {
      my ($self, $process) = @_;
      $process-&gt;pid;
      $process-&gt;exit_status;
      ...
    });
</pre>
<p>Emitted when child process is collected and it's exit status is available. Note: here are collected processes that weren't created with Mojo::IOLoop::ReadWriteProcess.</p> <h3>register</h3>
<pre>    $session-&gt;on(register =&gt; sub {
      my ($self, $process) = @_;
      $process-&gt;pid;
      $process-&gt;exit_status;
      ...
    });
</pre>
<p>Emitted when a process is registering to a session.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::IOLoop::ReadWriteProcess::Session inherits all attributes from Mojo::EventEmitter and implements the following new ones.</p> <h3>subreaper</h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess::Session qw(session);
    session-&gt;enable_subreaper;
    my $process = Mojo::IOLoop::ReadWriteProcess-&gt;new(code =&gt; sub { print &quot;Hello &quot;.$_[1] }, args =&gt; &quot;User&quot; );
    $process-&gt;start();
    $process-&gt;on( stop =&gt; sub { shift()-&gt;disable_subreaper } );
    $process-&gt;stop();
    # The process will print &quot;Hello User&quot;
</pre>
<p>Mark the current process (not the child) as subreaper on start. It's on invoker behalf to disable subreaper when process stops, as it marks the current process and not the child.</p> <h3>collect_status</h3>
<p>Defaults to 1, If enabled it will automatically collect the status of the children process. Disable it in case you want to manage your process child directly, and do not want to rely on automatic collect status. If you won't overwrite your &quot;SIGCHLD&quot; handler, the &quot;SIG_CHLD&quot; event will be still emitted.</p> <h3><b>handler()</b></h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess::Session qw(session);
    session-&gt;handler(sub {});
</pre>
<p>Default handler for SIG_CHLD processing, used when disable() is invoked.</p> <h2>METHODS</h2>
<p>Mojo::IOLoop::ReadWriteProcess::Session inherits all methods from Mojo::EventEmitter and implements the following new ones.</p> <h3><b>enable()</b></h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess::Session qw(session);
    session-&gt;enable();
</pre>
<p>Sets the SIG_CHLD handler.</p> <h3><b>disable()</b></h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess::Session qw(session);
    session-&gt;disable();
</pre>
<p>Disables the SIG_CHLD handler and reset with the previous one.</p> <h3><b>enable_subreaper()</b></h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess qw(process);
    my $p = process()-&gt;enable_subreaper;
    # or
    use Mojo::IOLoop::ReadWriteProcess::Session qw(session);
    session-&gt;enable_subreaper;
</pre>
<p>Mark the current process (not the child) as subreaper. This is used typically if you want to mark further children as subreapers inside other forks.</p>

<pre>    use Mojo::IOLoop::ReadWriteProcess::Session qw(session);
    my $master_p = process(
      sub {
        my $p = shift;
        $p-&gt;enable_subreaper;
        process(sub { sleep 4; exit 1 })-&gt;start();
        process(
          sub {
            sleep 4;
            process(sub { sleep 1; })-&gt;start();
          })-&gt;start();
        process(sub { sleep 4; exit 0 })-&gt;start();
        process(sub { sleep 4; die })-&gt;start();
        my $manager
          = process(sub { sleep 2 })-&gt;subreaper(1)-&gt;start();
        sleep 1 for (0 .. 10);
        $manager-&gt;stop;
        return session-&gt;all-&gt;size;
      });
    $master_p-&gt;subreaper(1);
    $master_p-&gt;on(collect_status =&gt; sub { $status++ });
    $master_p-&gt;on(stop =&gt; sub { shift()-&gt;disable_subreaper });
    $master_p-&gt;start();
    session-&gt;all-&gt;size();
    ....
</pre> <h3><b>disable_subreaper()</b></h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess qw(process);
    my $p = process()-&gt;disable_subreaper;
</pre>
<p>Unset the current process as subreaper.</p> <h3><b>prctl()</b></h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess qw(process);
    my $p = process();
    $p-&gt;prctl($option, $arg2, $arg3, $arg4, $arg5);
</pre>
<p>Internal function to execute and wrap the prctl syscall, accepts the same arguments as prctl.</p> <h3><b>reset()</b></h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess qw(session);
    session-&gt;reset;
</pre>
<p>Wipe the process tables.</p> <h3><b>clean()</b></h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess qw(session);
    session-&gt;clean;
</pre>
<p>Wipe the process tables, but before attempt to stop running procesess.</p> <h3><b>all()</b></h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess::Session qw(session);
    my $collection = session-&gt;all;
    $collection-&gt;size;
</pre>
<p>Returns a Mojo::Collection of Mojo::IOLoop::ReadWriteProcess that belongs to a session.</p> <h3><b>all_orphans()</b></h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess::Session qw(session);
    my $collection = session-&gt;all_orphans;
    $collection-&gt;size;
</pre>
<p>Returns a Mojo::Collection of Mojo::IOLoop::ReadWriteProcess of orphaned processes that belongs to a session. They are automatically turned into a Mojo::IOLoop::ReadWriteProcess, also if processes were created by fork().</p> <h3><b>all_processes()</b></h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess::Session qw(session);
    my $collection = session-&gt;all_processes;
    $collection-&gt;size;
</pre>
<p>Returns a Mojo::Collection of all Mojo::IOLoop::ReadWriteProcess known processes that belongs to a session.</p> <h3><b>contains()</b></h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess::Session qw(session);
    my $collection = session-&gt;contains(13443);
    $collection-&gt;size;
</pre>
<p>Returns true if the pid is contained in any of the process tables.</p> <h3><b>resolve()</b></h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess::Session qw(session);
    my $process = session-&gt;resolve(12233);
</pre>
<p>Returns the Mojo::IOLoop::ReadWriteProcess process identified by its pid if belongs to the process table.</p> <h3><b>orphan()</b></h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess::Session qw(session);
    my $process = session-&gt;orphan(12233);
</pre>
<p>Returns the Mojo::IOLoop::ReadWriteProcess process identified by its pid if belongs to the process table of unknown processes.</p> <h3><b>register()</b></h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess::Session qw(session);
    my $process = session-&gt;register('pid' =&gt; Mojo::IOLoop::ReadWriteProcess-&gt;new);
</pre>
<p>Register the Mojo::IOLoop::ReadWriteProcess process to the session.</p> <h3><b>unregister()</b></h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess::Session qw(session);
    my $process = session-&gt;unregister(123342);
</pre>
<p>Unregister the corresponding Mojo::IOLoop::ReadWriteProcess with the given pid.</p> <h3><b>collect()</b></h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess::Session qw(session);
    my $process = session-&gt;collect(123342 =&gt; 0 =&gt; undef);
</pre>
<p>Collect the status for the given pid.</p> <h3><b>protect()</b></h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess::Session qw(session);
    use POSIX;
    my $return = session-&gt;protect(sub { print &quot;Hello World\n&quot; });
    session-&gt;protect(sub { print &quot;Hello World\n&quot; } =&gt; SIGTERM);
</pre>
<p>Try to protect the execution of the callback from signal interrupts.</p> <h2>EXPORTS</h2> <h3><b>session()</b></h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess::Session qw(session);
    session-&gt;enable_subreaper;
</pre>
<p>Returns the Mojo::IOLoop::ReadWriteProcess::Session singleton.</p> <h2>DEBUGGING</h2>
<p>You can set the MOJO_EVENTEMITTER_DEBUG environment variable to get some advanced diagnostics information printed to STDERR.</p>

<pre>    MOJO_EVENTEMITTER_DEBUG=1
</pre>
<p>Also, you can set MOJO_PROCESS_DEBUG environment variable to get diagnostics about the process execution.</p>

<pre>    MOJO_PROCESS_DEBUG=1
</pre> <h2>LICENSE</h2>
<p>Copyright (C) Ettore Di Giacinto.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Ettore Di Giacinto &lt;edigiacinto@suse.com&gt;</p>
