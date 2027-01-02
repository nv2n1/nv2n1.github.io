---
title: "Test2::Harness::IPC(3)"
name: "test2-harness-ipc"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-harness-ipc/"
description: "Test2::Harness::IPC – Base class for modules that control child processes."
---

<p>Test2::Harness::IPC – Base class for modules that control child processes.</p> <h2>DESCRIPTION</h2>
<p>This module is the base class for all parts of Test2::Harness that have to do process management.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>$pid = $ipc-&gt;pid</dt> 
<dd>The root PID of the IPC object.</dd> 
<dt>$hashref = $ipc-&gt;handlers</dt> 
<dd>Custom signal handlers specific to the IPC object.</dd> 
<dt>$hashref = $ipc-&gt;procs</dt> 
<dd>Hashref of &quot;$pid =&gt; $proc&quot; where $proc is an instance of Test2::Harness::IPC::Proc.</dd> 
<dt>$hashref = $ipc-&gt;procs_by_cat</dt> 
<dd>Hashref of &quot;$category =&gt; { $pid =&gt; $proc }&quot;.</dd> 
<dt>$hashref = $ipc-&gt;waiting</dt> 
<dd>Hashref of processes that have finished, but have not been handled yet. <p>This is an implementation detail you should not rely on.</p> </dd> 
<dt>$float = $ipc-&gt;wait_time</dt> 
<dd>How long to sleep between loops when in a wait cycle.</dd> 
<dt>$bool = $ipc-&gt;started</dt> 
<dd>True if the IPC process has started.</dd> 
<dt>$ipc-&gt;sig_count</dt> 
<dd>Implementation detail, used to break wait loops when signals are received.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>$ipc-&gt;start</dt> 
<dd>Start the IPC management (Insert signal handlers).</dd> 
<dt>$ipc-&gt;stop</dt> 
<dd>Stop the IPC management (Remove signal handlers).</dd> 
<dt>$ipc-&gt;set_sig_handler($sig, sub { ... })</dt> 
<dd>Set a custom signal handler. This is a safer version of &quot;local %SIG{$sig}&quot; for use with IPC. <p>The callback will get exactly one argument, the name of the signal that was recieved.</p> </dd> 
<dt>$ipc-&gt;handle_sig($sig)</dt> 
<dd>Handle the specified signal. Will cause process exit if the signal has no handler.</dd> 
<dt>$ipc-&gt;<b>killall()</b></dt> 
 
<dt>$ipc-&gt;killall($sig)</dt> 
<dd>Kill all tracked child process with the given signal. &quot;TERM&quot; is used if no signal is specified. <p>This will not wait on the processes, you must call &quot;$ipc-&gt;wait()&quot;.</p> </dd> 
<dt>$ipc-&gt;check_timeouts</dt> 
<dd>This is a no-op on the IPC base class. This is called every loop of &quot;$ipc-&gt;wait&quot;. If you subclass the IPC class you can fill this in to make processes timeout if needed.</dd> 
<dt>$ipc-&gt;check_for_fork</dt> 
<dd>This is used a lot internally to check if this is a forked process. If this is a forked process the IPC object is completely reset with no remaining internal state (except signal handlers).</dd> 
<dt>$ipc-&gt;set_proc_exit($proc, @args)</dt> 
<dd>Calls &quot;$proc-&gt;set_exit(@args)&quot;. This is called by &quot;$ipc-&gt;wait&quot;. You can override it to add custom tasks when a process exits.</dd> 
<dt>$int = $ipc-&gt;<b>wait()</b></dt> 
 
<dt>$int = $ipc-&gt;wait(%params)</dt> 
<dd>Wait on processes, return the number found. <p>Default is non-blocking.</p> <p>Options:</p> </dd>
</dl> <dl> 
<dt>timeout =&gt; $float</dt> 
<dd>If a blocking paremeter is provided this can be used to break the wait after a timeout. Time::HiRes is used, so timeout is in seconds with decimals.</dd> 
<dt>all =&gt; $bool</dt> 
<dd>Block until <b>ALL</b> processes are done.</dd> 
<dt>cat =&gt; $category</dt> 
<dd>Block until at least 1 process from the category is complete.</dd> 
<dt>all_cat =&gt; $category</dt> 
<dd>Block until <b>ALL</b> processes from the category are complete.</dd> 
<dt>block =&gt; $bool</dt> 
<dd>Block until at least 1 process is complete.</dd>
</dl> 
<dl> 
<dt>$ipc-&gt;watch($proc)</dt> 
<dd>Add a process to be monitored.</dd> 
<dt>$proc = $ipc-&gt;spawn($proc)</dt> 
 
<dt>$proc = $ipc-&gt;spawn(%params)</dt> 
<dd>In the first form $proc is an instance of Test2::Harness::IPC::Proc that provides spawn_params(). <p>In the second form the following params are allowed:</p> <p>Anything supported by run_cmd() in Test2::Harness::Util::IPC.</p> </dd>
</dl> <dl> 
<dt>process_class =&gt; $CLASS</dt> 
<dd>Default is Test2::Harness::IPC::Process.</dd> 
<dt>command =&gt; $command</dt> 
<dd>Program command to call. This is required.</dd> 
<dt>env_vars =&gt; { ... }</dt> 
<dd>Specify custom environment variables for the new process.</dd>
</dl>  <h2>SOURCE</h2>
<p>The source code repository for Test2-Harness can be found at <i>http://github.com/Test-More/Test2-Harness/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2020 Chad Granum &lt;exodist7@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
