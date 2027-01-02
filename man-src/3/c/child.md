---
title: "Child(3)"
name: "child"
section: "3"
letter: "c"
url: "/docs/linux/man/3-child/"
description: "Child – Object oriented simple interface to fork()"
---

<p>Child – Object oriented simple interface to fork()</p> <h2>DESCRIPTION</h2>
<p>Fork is too low level, and difficult to manage. Often people forget to exit at the end, reap their children, and check exit status. The problem is the low level functions provided to do these things. Throw in pipes for IPC and you just have a pile of things nobody wants to think about.</p>
<p>Child is an Object Oriented interface to fork. It provides a clean way to start a child process, and manage it afterwords. It provides methods for running, waiting, killing, checking, and even communicating with a child process.</p>
<p><b>NOTE</b>: <b>kill()</b> is unpredictable on windows, strawberry perl sends the kill signal to the parent as well as the child.</p> <h2>SYNOPSIS</h2>
<h3>BASIC</h3><pre><code>    use Child;
    my $child = Child-&gt;new(sub {
        my ( $parent ) = @_;
        ....
        # exit() is called for you at the end.
    });
    my $proc = $child-&gt;start;
    # Kill the child if it is not done
    $proc-&gt;is_complete || $proc-&gt;kill(9);
    $proc-&gt;wait; #blocking</code></pre><h3>IPC</h3><pre><code>    # Build with IPC
    my $child2 = Child-&gt;new(sub {
        my $self = shift;
        $self-&gt;say("message1");
        $self-&gt;say("message2");
        my $reply = $self-&gt;read(1);
    }, pipe =&gt; 1 );
    my $proc2 = $child2-&gt;start;
    # Read (blocking)
    my $message1 = $proc2-&gt;read();
    my $message2 = $proc2-&gt;read();
    $proc2-&gt;say("reply");</code></pre><h3>SHORTCUT</h3><p>Child can export the child() shortcut function when requested. This function creates and starts the child process in one action.</p><pre><code>    use Child qw/child/;
    my $proc = child {
        my $parent = shift;
        ...
    };</code></pre><p>You can also request IPC:</p><pre><code>    use Child qw/child/;
    my $child = child {
        my $parent = shift;
        ...
    } pipe =&gt; 1;</code></pre><h2>DETAILS</h2>
<p>First you define a child, you do this by constructing a Child object. Defining a child does not start a new process, it is just the way to define what the new process will look like. Once you have defined the child you can start the process by calling $child-&gt;<b>start()</b>. One child object can start as many processes as you like.</p>
<p>When you start a child an Child::Link::Proc object is returned. This object provides multiple useful methods for interacting with your process. Within the process itself an Child::Link::Parent is created and passed as the only parameter to the function used to define the child. The parent object is how the child interacts with its parent.</p> <h2>PROCESS MANAGEMENT METHODS</h2>
<dl> 
<dt>@procs = Child-&gt;<b>all_procs()</b></dt> 
<dd>Get a list of all the processes that have been started. This list is cleared in processes when they are started; that is a child will not list its siblings.</dd> 
<dt>@pids = Child-&gt;<b>all_proc_pids()</b></dt> 
<dd>Get a list of all the pids of processes that have been started.</dd> 
<dt>Child-&gt;<b>wait_all()</b></dt> 
<dd>Call <b>wait()</b> on all processes.</dd>
</dl> <h2>EXPORTS</h2>
<dl> 
<dt>$proc = child( sub { ... } )</dt> 
 
<dt>$proc = child { ... }</dt> 
 
<dt>$proc = child( sub { ... }, $plugin, @data )</dt> 
 
<dt>$proc = child { ... } $plugin =&gt; @data</dt> 
<dd>Create and start a process in one action.</dd>
</dl> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>$child = Child-&gt;new( sub { ... } )</dt> 
 
<dt>$child = Child-&gt;new( sub { ... }, $plugin, @plugin_data )</dt> 
<dd>Create a new Child object. Does not start the child.</dd>
</dl> <h2>OBJECT METHODS</h2>
<dl> 
<dt>$proc = $child-&gt;<b>start()</b></dt> 
<dd>Start the child process.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>Child::Link::Proc</dt> 
<dd>The proc object that is returned by $child-&gt;<b>start()</b></dd> 
<dt>Child::Link::Parent</dt> 
<dd>The parent object that is provided as the argument to the function used to define the child.</dd> 
<dt>Child::Link::IPC</dt> 
<dd>The base class for IPC plugin link objects. This provides the IPC methods.</dd>
</dl> <h2>HISTORY</h2>
<p>Most of this was part of Parallel::Runner intended for use in the Fennec project. Fennec is being broken into multiple parts, this is one such part.</p> <h2>FENNEC PROJECT</h2>
<p>This module is part of the Fennec project. See Fennec for more details. Fennec is a project to develop an extendable and powerful testing framework. Together the tools that make up the Fennec framework provide a potent testing environment.</p>
<p>The tools provided by Fennec are also useful on their own. Sometimes a tool created for Fennec is useful outside the greater framework. Such tools are turned into their own projects. This is one such project.</p>
<dl> 
<dt>Fennec - The core framework</dt> 
<dd>The primary Fennec project that ties them all together.</dd>
</dl> <h2>AUTHORS</h2>
<p>Chad Granum exodist7@gmail.com</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010 Chad Granum</p>
<p>Child is free software; Standard perl licence.</p>
<p>Child is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the license for more details.</p>
