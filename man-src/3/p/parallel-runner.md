---
title: "Parallel::Runner(3)"
name: "parallel-runner"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parallel-runner/"
description: "Parallel::Runner – An object to manage running things in parallel processes."
---

<p>Parallel::Runner – An object to manage running things in parallel processes.</p> <h2>DESCRIPTION</h2>
<p>There are several other modules to do this, you probably want one of them. This module exists as a super specialised parallel task manager. You create the object with a process limit and callbacks for what to do while waiting for a free process slot, as well as a callback for what a process should do just before exiting.</p>
<p>You must explicitly call $runner-&gt;<b>finish()</b> when you are done. If the runner is destroyed before it's children are finished a warning will be generated and your child processes will be killed, by force if necessary.</p>
<p>If you specify a maximum of 1 then no forking will occur, and <b>run()</b> will block until the coderef returns. You can force a fork by providing a boolean true value as the second argument to <b>run()</b>, this will force the runner to fork before running the coderef, however <b>run()</b> will still block until it the child exits.</p> <h2>SYNOPSYS</h2>
<pre>    #!/usr/bin/perl
    use strict;
    use warnings;
    use Parallel::Runner;
    my $runner = Parallel::Runner-&gt;new(4);
    $runner-&gt;run( sub { ... } );
    $runner-&gt;run( sub { ... } );
    $runner-&gt;run( sub { ... } );
    $runner-&gt;run( sub { ... } );
    # This will block until one of the previous 4 finishes
    $runner-&gt;run( sub { ... } );
    # Do not forget this.
    $runner-&gt;finish;
</pre> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>$runner = $class-&gt;new( $max, $accessor =&gt; $value, ... );</dt> 
<dd>Create a new instance of Parallel::Runner. $accessor can be anything listed under the ACCESSORS section. $max should be the maximum number of processes allowed, defaults to 1.</dd>
</dl> <h2>ACCESSORS</h2>
<p>These are simple accessors, providing an argument sets the accessor to that argument, no argument it simply returns the current value.</p>
<dl> 
<dt>$val = $runner-&gt;data_callback( \&amp;callback )</dt> 
<dd>If this is specified than IPC will be automatically enabled, and the final return from each process will be passed into this handler in the main process. Due to the way IPC works only strings/numerical data is passed, if you need to pass a ref you will need to serialize it yourself before returning it, followed by deserializing it in your callback. <p>Example:</p>  <pre>    # Place to put the accumulated data
    my @accum_data;
    # Create the runner with a callback that pushes the data onto our array.
    $runner = $CLASS-&gt;new( 2,
        data_callback =&gt; sub {
            my ($data) = @_;
            push @accum_data =&gt; $data;
        },
    );
    # 4 processes that return data
    $runner-&gt;run( sub { return &quot;foo&quot; });
    $runner-&gt;run( sub { return &quot;bar&quot; });
    $runner-&gt;run( sub { return &quot;baz&quot; });
    $runner-&gt;run( sub { return &quot;bat&quot; });
    $runner-&gt;finish;
    # Verify the data (order is not predictable)
    is_deeply(
        [ sort @accum_data ],
        [ sort qw/foo bar baz bat/ ],
        &quot;Got all data returned by subprocesses&quot;
    );
    </pre> </dd> 
<dt>$val = $runner-&gt;exit_callback( \&amp;callback )</dt> 
<dd>Codref to call just before a child exits (called within child)</dd> 
<dt>$val = $runner-&gt;iteration_delay( $float );</dt> 
<dd>How long to wait per iterate if nothing has changed.</dd> 
<dt>$val = $runner-&gt;iteration_callback( $newval )</dt> 
<dd>Coderef to call multiple times in a loop while <b>run()</b> is blocking waiting for a process slot.</dd> 
<dt>$val = $runner-&gt;reap_callback( $newval )</dt> 
<dd>Codref to call whenever a pid is reaped using waitpid. The callback sub will be passed 3 values The first is the exit status of the child process. The second is the pid of the child process. The third used to be the return of waitpid, but this is deprecated as Child is now used and throws an exception when waitpid is not what it should be. The third is simply the pid of the child process again. The final argument is the child process object itself.  <pre>    $runner-&gt;reap_callback( sub {
        my ( $status, $pid, $pid_again, $proc ) = @_;
        # Status as returned from system, so 0 is good, 1+ is bad.
        die &quot;Child $pid did not exit 0&quot;
            if $status;
    });
    </pre> </dd> 
<dt>@children = $runner-&gt;children( @append )</dt> 
<dd>Returns a list of Child::Link::Proc objects.</dd> 
<dt>$val = $runner-&gt;<b>pid()</b></dt> 
<dd>pid of the parent process</dd> 
<dt>$val = $runner-&gt;max( $newval )</dt> 
<dd>Maximum number of children</dd>
</dl> <h2>OBJECT METHODS</h2>
<dl> 
<dt>run( $code )</dt> 
 
<dt>run( $code, $force_fork )</dt> 
<dd>Run the specified code in a child process. Blocks if no free slots are available. Force fork can be used to force a fork when max is 1, however it will still block until the child exits.</dd> 
<dt><b>finish()</b></dt> 
 
<dt>finish( $timeout )</dt> 
 
<dt>finish( $timeout, $timeoutcallback )</dt> 
<dd>Wait for all children to finish, then clean up after them. If a timeout is specified it will return after the timeout regardless of wether or not children have all exited. If there is a timeout call back then that code will be run upon timeout just before the method returns. <p>NOTE: DO NOT LET YOUR RUNNER BE DESTROYED BEFORE FINISH COMPLETES WITHOUT A TIMEOUT.</p> <p>the runner will kill all children, possibly with force if your runner is destroyed with children still running, or not waited on.</p> </dd> 
<dt>killall( $sig )</dt> 
<dd>Send all children the specified kill signal.</dd> 
<dt><b>DESTROY()</b></dt> 
<dd>Automagically called when the object is destroyed. If called while children are running it will forcefully clean up after you as follows: <p>1) Sends an ugly warning.</p> <p>2) Will first give all your children 1 second to complete.</p> <p>Windows) Strawberry fails with processes, so on windows DESTROY will wait as long as needed, possibly forever.</p> <p>3) Sends kill signal 15 to all children then waits up to 4 seconds.</p> <p>4) Sends kill signal 9 to any remaining children then waits up to 10 seconds</p> <p>5) Gives up and returns</p> </dd>
</dl> <h2>FENNEC PROJECT</h2>
<p>This module is part of the Fennec project. See Fennec for more details. Fennec is a project to develop an extendable and powerful testing framework. Together the tools that make up the Fennec framework provide a potent testing environment.</p>
<p>The tools provided by Fennec are also useful on their own. Sometimes a tool created for Fennec is useful outside the greater framework. Such tools are turned into their own projects. This is one such project.</p>
<dl> 
<dt>Fennec - The core framework</dt> 
<dd>The primary Fennec project that ties them all together.</dd>
</dl> <h2>AUTHORS</h2>
<p>Chad Granum exodist7@gmail.com</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010 Chad Granum</p>
<p>Parallel-Runner is free software; Standard perl licence.</p>
<p>Parallel-Runner is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the license for more details.</p>
