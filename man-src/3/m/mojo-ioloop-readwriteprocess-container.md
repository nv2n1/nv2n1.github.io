---
title: "Mojo::IOLoop::ReadWriteProcess::Container(3)"
name: "mojo-ioloop-readwriteprocess-container"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-ioloop-readwriteprocess-container/"
description: "Mojo::IOLoop::ReadWriteProcess::Container – (kinda) Pure Perl containers."
---

<p>Mojo::IOLoop::ReadWriteProcess::Container – (kinda) Pure Perl containers.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Mojo::IOLoop::ReadWriteProcess::Container qw(container);
    use Mojo::IOLoop::ReadWriteProcess qw(process);
    my $container = container(
      pid_isolation =&gt; 1,  # Best-effort, as depends on where you run it (you need CAP_SYS_ADMIN)
      subreaper =&gt; 1,
      group   =&gt; "my_org",
      name    =&gt; "my_process",
      process =&gt; process(
        sub {
          # Exec, fork ..
          process(sub { warn "\o/"; sleep 42;  })-&gt;start;
          process(sub { warn "\o/"; sleep 42; })-&gt;start;
          process(
            sub {
              process(
                sub {
                  process(sub { warn "\o/"; sleep 42; })-&gt;start;
                  warn "\o/";
                  sleep 400;
                  warn "\o/";
                })-&gt;start;
              warn "Hey";
              sleep 42;
              warn "\o/";
            })-&gt;start;
          sleep 42;
        }
      )-&gt;separate_err(0));
    $container-&gt;start();
    $container-&gt;is_running;
    $container-&gt;stop;
    my @procs = $container-&gt;cgroups-&gt;first-&gt;processes;
    $container-&gt;cgroups-&gt;first-&gt;pid-&gt;max(300);
    $container-&gt;process-&gt;on(stop =&gt; sub { print "Main container process stopped!" });</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::IOLoop::ReadWriteProcess::Container ties anonymous functions or a Mojo::IOLoop::ReadWriteProcess object to different sets of Mojo::IOLoop::ReadWriteProcess::CGroup implementations.</p>
<p>When the &quot;pid_isolation&quot; attribute is set, it needs special permissions (CAP_SYS_ADMIN capabilities). This module uses features that are only available on Linux, and requires cgroups and capability (CAP_SYS_ADMIN) for unshare syscalls to achieve pid isolation.</p> <h2>EVENTS</h2>
<p>Mojo::IOLoop::ReadWriteProcess inherits all events from Mojo::EventEmitter and can emit the following new ones.</p> <h3>start</h3>
<pre> $container-&gt;on(start =&gt; sub {
   my ($process) = @_;
    ...
 });
</pre>
<p>Emitted when the container starts.</p> <h3>stop</h3>
<pre> $container-&gt;on(stop =&gt; sub {
   my ($container) = @_;
   ...
 });
</pre>
<p>Emitted when the container stops.</p> <h3>process_error</h3>
<pre> $container-&gt;on(container_error =&gt; sub {
   my ($e) = @_;
   my @errors = @{$e};
 });
</pre>
<p>Emitted when the container produce errors.</p> <h2>METHODS</h2>
<p>Mojo::IOLoop::ReadWriteProcess::Container inherits all methods from Mojo::EventEmitter and implements the following new ones.</p> <h3>start</h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess::Container qw(container);
    use Mojo::IOLoop::ReadWriteProcess qw(process);
    my $c = container( name=&gt;&quot;test&quot;, process =&gt; sub { print &quot;Hello!&quot; });
    $c-&gt;start();
</pre>
<p>Starts the container, it's main process is a Mojo::IOLoop::ReadWriteProcess, contained in the process() attribute. On stop it will terminate every process included in the cgroups attribute.</p> <h3>is_running</h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess::Container qw(container);
    use Mojo::IOLoop::ReadWriteProcess qw(process);
    my $c = container( name=&gt;&quot;test&quot;, process =&gt; sub { print &quot;Hello!&quot; });
    $c-&gt;is_running();
</pre>
<p>Returns 1 if the container is running.</p> <h3>stop</h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess::Container qw(container);
    use Mojo::IOLoop::ReadWriteProcess qw(process);
    my $c = container( name=&gt;&quot;test&quot;, process =&gt; sub { print &quot;Hello!&quot; })-&gt;start;
    $c-&gt;stop();
</pre>
<p>Stops the container and kill all the processes belonging to the cgroup. It also registers all the unknown processes to the current Mojo::IOLoop::ReadWriteProcess::Session.</p> <h3>wait_stop</h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess::Container qw(container);
    use Mojo::IOLoop::ReadWriteProcess qw(process);
    my $c = container( name=&gt;&quot;test&quot;, process =&gt; sub { print &quot;Hello!&quot; })-&gt;start;
    $c-&gt;wait_stop();
</pre>
<p>Wait before stopping the container.</p> <h3>wait</h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess::Container qw(container);
    use Mojo::IOLoop::ReadWriteProcess qw(process);
    my $c = container( name=&gt;&quot;test&quot;, process =&gt; sub { print &quot;Hello!&quot; })-&gt;start;
    $c-&gt;wait();
</pre>
<p>Wait the container to stop</p> <h3>migrate_process</h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess::Container qw(container);
    use Mojo::IOLoop::ReadWriteProcess qw(process);
    my $c = container( name=&gt;&quot;test&quot;, process =&gt; sub { print &quot;Hello!&quot; })-&gt;start;
    $c-&gt;migrate_process(42);
</pre>
<p>Migrate the given process to the container cgroup.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::IOLoop::ReadWriteProcess::Container inherits all attributes from Mojo::EventEmitter and implements the following new ones.</p> <h3>name</h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess::Container qw(container);
    use Mojo::IOLoop::ReadWriteProcess qw(process);
    use Mojo::IOLoop::ReadWriteProcess::CGroup qw(cgroupv1);
    use Mojo::Collection 'c';
    my $container = container( name =&gt; &quot;test&quot;, process =&gt; sub { print &quot;Hello!&quot; } );
    $container-&gt;session-&gt;on(register =&gt; sub { ... });
    $container-&gt;start();
</pre>
<p>Sets the container name. It creates in the indicated (or default) cgroups a sub-tree with the container name.</p>
<p>This means that cgroups settings can be done also outside of the container object:</p>

<pre>    use Mojo::IOLoop::ReadWriteProcess::CGroup qw(cgroupv1);
    use Mojo::IOLoop::ReadWriteProcess::Container qw(container);
    my $container = container( name =&gt; &quot;test&quot;, process =&gt; sub { print &quot;Hello!&quot; } );
    cgroupv1-&gt;from($continer-&gt;cgroups-&gt;first-&gt;_group)-&gt;pid-&gt;max(100);
</pre>
<p>As cgroups are represented by path, you can set options directly from controllers objects that are pointing to the same cgroup slice.</p> <h3>group</h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess::Container qw(container);
    use Mojo::IOLoop::ReadWriteProcess qw(process);
    use Mojo::IOLoop::ReadWriteProcess::CGroup qw(cgroupv2);
    use Mojo::Collection 'c';
    my $container = container( name =&gt; &quot;bar&quot;, group =&gt; &quot;foo&quot;, process =&gt; sub { print &quot;Hello!&quot; } );
    my $container2 = container( name =&gt; &quot;bar2&quot;, group =&gt; &quot;foo&quot;, process =&gt; sub { print &quot;Hello!&quot; } );
    $container-&gt;start();
    $container2-&gt;start();
    my $group_cgroup = cgroupv2-&gt;from($container2-&gt;cgroups-&gt;first-&gt;parent);
    $group_cgroup-&gt;pid-&gt;max(200);
</pre>
<p>Sets the container group. If containers are sharing the same group they will inherit the same CGroup parent path, in such way it is possible to create controllers pointing to it and set specific options for the whole group.</p> <h3>pid_isolation</h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess::Container qw(container);
    use Mojo::IOLoop::ReadWriteProcess qw(process);
    use Mojo::IOLoop::ReadWriteProcess::CGroup qw(cgroupv1);
    use Mojo::Collection 'c';
    my $container = container( pid_isolation =&gt; 1, process =&gt; sub { print &quot;Hello!&quot; } );
    $container-&gt;session-&gt;on(register =&gt; sub { ... });
    $container-&gt;start();
</pre>
<p>If set, the process will see itself as PID 1. It needs CAP_SYS_ADMIN capabilities set on the executable (or run as root).</p> <h3>pre_migrate</h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess::Container qw(container);
    use Mojo::IOLoop::ReadWriteProcess qw(process);
    my $container = container( pre_migrate =&gt; 1, process =&gt; sub { print &quot;Hello!&quot; } );
    $container-&gt;session-&gt;on(register =&gt; sub { ... });
    $container-&gt;start();
</pre>
<p>If set, the process will migrate itself into the cgroup.</p> <h3>clean_cgroup</h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess::Container qw(container);
    use Mojo::IOLoop::ReadWriteProcess qw(process);
    my $container = container( clean_cgroup =&gt; 1, process =&gt; sub { print &quot;Hello!&quot; });
    $container-&gt;session-&gt;on(register =&gt; sub { ... });
    $container-&gt;start();
</pre>
<p>If set, attempts to destroy the cgroup after the process terminated its execution.</p> <h3>subreaper</h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess::Container qw(container);
    use Mojo::IOLoop::ReadWriteProcess qw(process);
    my $c = container(subreaper =&gt; 1, name=&gt;&quot;test&quot;, process =&gt; sub { print &quot;Hello!&quot; });
    $c-&gt;start();
</pre>
<p>Enable subreaper mode inside the child process.</p> <h3>process</h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess::Container qw(container);
    use Mojo::IOLoop::ReadWriteProcess qw(process);
    my $c = container(process =&gt; sub { print &quot;Hello!&quot; });
    my $c = container(process =&gt; sub { print &quot;Hello!&quot; });
    $c-&gt;start();
</pre>
<p>The process to run. It can be an anonymous function or a Mojo::IOLoop::ReadWriteProcess object.</p> <h3>namespace</h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess::Container qw(container);
    use Mojo::IOLoop::ReadWriteProcess qw(process);
    my $c = container(process =&gt; sub { print &quot;Hello!&quot; });
    $c-&gt;namespace-&gt;unshare(0); # All
    $c-&gt;start();
</pre>
<p>Set/Return Mojo::IOLoop::ReadWriteProcess::Namespace object. It's main use is to invoke syscalls.</p> <h3>session</h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess::Container qw(container);
    use Mojo::IOLoop::ReadWriteProcess qw(process);
    my $c = container(process =&gt; process(sub { print &quot;Hello!&quot; }));
    $c-&gt;session-&gt;on(register =&gt; sub { ... });
    $c-&gt;start();
</pre>
<p>Returns/Set the Mojo::IOLoop::ReadWriteProcess::Session singleton object.</p> <h3>unshare</h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess::Container qw(container);
    use Mojo::IOLoop::ReadWriteProcess qw(process);
    use Mojo::IOLoop::ReadWriteProcess::Namespace qw( CLONE_NEWPID CLONE_NEWNS );
    my $c = container( unshare=&gt; CLONE_NEWPID | CLONE_NEWNS, process =&gt; sub { print &quot;Hello!&quot; } );
    $c-&gt;session-&gt;on(register =&gt; sub { ... });
    $c-&gt;start();
</pre>
<p>Returns/Set the unshare syscall options. See man <b><a href="/docs/linux/man/2-unshare/">unshare</a></b>(2) for further documentation.</p> <h3>cgroups</h3>
<pre>    use Mojo::IOLoop::ReadWriteProcess::Container qw(container);
    use Mojo::IOLoop::ReadWriteProcess qw(process);
    use Mojo::IOLoop::ReadWriteProcess::CGroup qw(cgroupv1);
    use Mojo::Collection 'c';
    my $container = container(process =&gt; sub { print &quot;Hello!&quot; });
    $container-&gt;cgroups( c(cgroupv1(controller =&gt; 'pids'), cgroupv1(controller =&gt; 'memory')) );
    $container-&gt;session-&gt;on(register =&gt; sub { ... });
    $container-&gt;start();
</pre>
<p>Returns/Set a Mojo::Collection collection of CGroups where the process should belong to. If used with a single CGroup, you don't need to pass the Mojo::Collection object:</p>

<pre>    use Mojo::IOLoop::ReadWriteProcess::Container qw(container);
    use Mojo::IOLoop::ReadWriteProcess qw(process);
    use Mojo::IOLoop::ReadWriteProcess::CGroup qw(cgroupv1);
    use Mojo::Collection 'c';
    my $container = container(cgroups=&gt; cgroupv1(controller =&gt; 'pids'), process =&gt; sub { print &quot;Hello!&quot; });
    $container-&gt;session-&gt;on(register =&gt; sub { ... });
    $container-&gt;start();
</pre> <h2>DEBUGGING</h2>
<p>You can set the MOJO_EVENTEMITTER_DEBUG environment variable to get some advanced diagnostics information printed to STDERR.</p>

<pre>    MOJO_EVENTEMITTER_DEBUG=1
</pre>
<p>Also, you can set MOJO_PROCESS_DEBUG environment variable to get diagnostics about the process execution.</p>

<pre>    MOJO_PROCESS_DEBUG=1
</pre> <h2>LICENSE</h2>
<p>Copyright (C) Ettore Di Giacinto.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Ettore Di Giacinto &lt;edigiacinto@suse.com&gt;</p>
