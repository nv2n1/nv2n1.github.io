---
title: "Proc::WaitStat(3)"
name: "proc-waitstat"
section: "3"
letter: "p"
url: "/docs/linux/man/3-proc-waitstat/"
description: "Proc::WaitStat – Interpret and act on wait() status values"
---

<p>Proc::WaitStat – Interpret and act on wait() status values</p> <h2>SYNOPSIS</h2>
<pre><code>    $description = waitstat $?;
    exit waitstat_reuse $?;
    waitstat_die $?, 'program-name';
    close_die COMMAND, 'program-name';</code></pre><h2>DESCRIPTION</h2>
<p>This module contains functions for interpreting and acting on wait status values.</p>
<p>Nothing is exported by default.</p>
<dl> 
<dt><b>waitstat</b> <i>wait-status</i></dt> 
<dd>Returns a string representation of <b>wait()</b> status value <i>wait-status</i>. Values returned are like &quot;0&quot; and &quot;64&quot; and &quot;killed (SIGHUP)&quot;. <p>This function is prototyped to take a single scalar argument.</p> </dd> 
<dt><b>waitstat_reuse</b> <i>wait-status</i></dt> 
<dd>Turn <i>wait-status</i> into a value which can be passed to <b>exit</b>, converted in the same manner the shell uses. If <i>wait-status</i> indicates a normal exit, return the exit value. If <i>wait-status</i> instead indicates death by signal, return 128 plus the signal number. <p>This function is prototyped to take a single scalar argument.</p> </dd> 
<dt><b>waitstat_die</b> <i>wait-status</i> <i>program-name</i></dt> 
<dd><b>die()</b> if <i>wait-status</i> is non-zero (mentioning <i>program-name</i> as the source of the error). <p>This function is prototyped to take two scalar arguments.</p> </dd> 
<dt><b>close_die</b> <i>filehandle</i> <i>name</i></dt> 
<dd>Close <i>filehandle</i>, if that fails <b>die()</b> with an appropriate message which refers to <i>name</i>. This handles failed closings of both programs and files properly. <p>This function is prototyped to take a filehandle (actually, a glob ref) and a scalar.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<pre>    close SENDMAIL;
    exit if $? == 0;
    log &quot;sendmail failure: &quot;, waitstat $?;
    exit EX_TEMPFAIL;
    $pid == waitpid $pid, 0 or croak &quot;Failed to reap $pid: $!&quot;;
    exit waitstat_reuse $?;
    $output = `some-program -with args`;
    waitstat_die $?, 'some-program';
    print &quot;Output from some-process:\n&quot;, $output;
    open PROGRAM, '| post-processor' or die &quot;Can't fork: $!&quot;;
    while (&lt;IN&gt;) {
        print PROGRAM pre_process $_
            or die &quot;Error writing to post-processor: $!&quot;;
    }
    # This handles both flush failures at close time and a non-zero exit
    # from the subprocess.
    close_die PROGRAM, 'post-processor';
</pre> <h2>AUTHOR</h2>
<p>Roderick Schertler &lt;<i>roderick@argon.org</i>&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>IPC::Signal</b>(3pm).</p>
