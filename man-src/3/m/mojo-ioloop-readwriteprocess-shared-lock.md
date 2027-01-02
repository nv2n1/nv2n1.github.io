---
title: "Mojo::IOLoop::ReadWriteProcess::Shared::Lock(3)"
name: "mojo-ioloop-readwriteprocess-shared-lock"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-ioloop-readwriteprocess-shared-lock/"
description: "Mojo::IOLoop::ReadWriteProcess::Shared::Lock – IPC Lock"
---

<p>Mojo::IOLoop::ReadWriteProcess::Shared::Lock – IPC Lock</p> <h2>SYNOPSIS</h2>
<pre><code>    use Mojo::IOLoop::ReadWriteProcess qw(process queue lock);
    my $q = queue; # Create a Queue
    $q-&gt;pool-&gt;maximum_processes(10); # 10 Concurrent processes at maximum
    $q-&gt;queue-&gt;maximum_processes(50); # 50 is maximum total to be allowed in the queue
    $q-&gt;add(
      process(
        sub {
          my $l = lock(key =&gt; 42); # IPC Lock
          my $e = 1;
          if ($l-&gt;lock) { # Blocking lock acquire
            # Critical section
            $e = 0;
            $l-&gt;unlock;
          }
          exit($e);
        }
      )-&gt;set_pipes(0)-&gt;internal_pipes(0)) for 1 .. 20; # Fill with 20 processes
    $q-&gt;consume(); # Consume the processes</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::IOLoop::ReadWriteProcess::Shared::Lock uses IPC::Semaphore internally and creates a Lock from a semaphore that is available across different processes.</p> <h2>METHODS</h2>
<p>Mojo::IOLoop::ReadWriteProcess::Shared::Lock inherits all events from Mojo::IOLoop::ReadWriteProcess::Shared::Semaphore and implements the following new ones.</p> <h3>lock/unlock</h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess qw(lock);
    my $l = lock(key =&gt; &quot;42&quot;); # Create Lock with key 42
    if ($l-&gt;lock) { # Blocking call
      # Critical section
      ...
      $l-&gt;unlock; # Release the lock
    }
</pre>
<p>Acquire access to the lock and unlocks it.</p>
<p>lock() has the same arguments as Mojo::IOLoop::ReadWriteProcess::Shared::Semaphore acquire().</p> <h3>try_lock</h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess qw(lock);
    my $l = lock(key =&gt; &quot;42&quot;); # Create Lock with key 42
    if ($l-&gt;try_lock) { # Non Blocking call
      # Critical section
      ...
      $l-&gt;unlock; # Release the lock
    }
</pre>
<p>Try to acquire lock in a non-blocking way.</p> <h3>lock_section</h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess qw(lock);
    my $l = lock(key =&gt; 3331);
    my $e = 1;
    $l-&gt;lock_section(sub { $e = 0; die; }); # or also $l-&gt;section(sub { $e = 0 });
    $l-&gt;locked; # is 0
</pre>
<p>Executes a function inside a locked section. Errors are caught so lock is released in case of failures.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::IOLoop::ReadWriteProcess::Shared::Lock inherits all attributes from Mojo::IOLoop::ReadWriteProcess::Shared::Semaphore and provides the following new ones.</p> <h3>flags</h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess qw(lock);
    use IPC::SysV qw(IPC_CREAT IPC_EXCL S_IRUSR S_IWUSR);
    my $l = lock(flags=&gt; IPC_CREAT | IPC_EXCL | S_IRUSR | S_IWUSR);
</pre>
<p>Sets flag for the lock. In such way you can limit the access to the lock, e.g. to specific user/group process.</p> <h3>key</h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess qw(lock);
    my $l = lock(key =&gt; 42);
</pre>
<p>Sets the lock key that is used to retrieve the lock among different processes, must be an integer.</p> <h3>locked</h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess qw(lock);
    my $l = lock(key =&gt; 42);
    $l-&gt;lock_section(sub {
      $l-&gt;locked; # 1
    });
    $l-&gt;locked; # 0
</pre>
<p>Returns the lock status</p> <h2>DEBUGGING</h2>
<p>You can set MOJO_PROCESS_DEBUG environment variable to get diagnostics about the process execution.</p>

<pre>    MOJO_PROCESS_DEBUG=1
</pre> <h2>LICENSE</h2>
<p>Copyright (C) Ettore Di Giacinto.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Ettore Di Giacinto &lt;edigiacinto@suse.com&gt;</p>
