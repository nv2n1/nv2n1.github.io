---
title: "Proc::Terminator(3)"
name: "proc-terminator"
section: "3"
letter: "p"
url: "/docs/linux/man/3-proc-terminator/"
description: "Proc::Terminator – Conveniently terminate processes"
---

<p>Proc::Terminator – Conveniently terminate processes</p> <h2>SYNOPSIS</h2>
<pre><code>    use Proc::Terminator;
    
    # Try and kill $pid using various methods, waiting
    # up to 20 seconds
    
    proc_terminate($pid, max_wait =&gt; 20);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Proc::Terminator&quot; provides a convenient way to kill a process, often useful in utility and startup functions which need to ensure the death of an external process.</p>
<p>This module provides a simple, blocking, and procedural interface to kill a process or multiple processes (not tested), and not return until they are all dead.</p>
<p>&quot;Proc::Terminator&quot; can know if you do not have permissions to kill a process, if the process is dead, and other interesting tidbits.</p>
<p>It also provides for flexible options in the type of death a process will experience. Whether it be slow or immediate.</p>
<p>This module exports a single function, &quot;proc_terminate&quot;</p> <h3>&quot;proc_terminate($pids, %options)&quot;</h3>
<p>Will try to terminate $pid, waiting until the process is no longer alive, or until a fatal error happens (such as a permissions issue).</p>
<p>$pid can either be a single PID (a scalar), or a reference to an array of <i>multiple</i> PIDs, in which case they are all attempted to be killed, and the function only returning once all of them are dead (or when no possible kill alternatives remain).</p>
<p>The %options is a hash of options which control the behavior for trying to terminate the pid(s).</p>
<dl> 
<dt>&quot;max_wait&quot;</dt> 
<dd>Specify the time (in seconds) that the function should try to spend killing the provided PIDs. The function is guaranteed to not wait longer than &quot;max_wait&quot;. <p>This parameter can also be a fractional value (and is passed to Time::HiRes).</p> <p><i>DEFAULT</i>: 10 Seconds.</p> </dd> 
<dt>&quot;siglist&quot;</dt> 
<dd>An array of signal constants (use POSIX's &quot;:signal_h&quot; to get them). <p>The signals are tried in order, until there are no more signals remaining.</p> <p>Sometimes applications do proper cleanup on exit with a 'proper' signal such as &quot;SIGINT&quot;.</p> <p>The default value for this parameter</p> <p>The default signal list can be found in @Proc::Terminator::DefaultSignalOrder</p> <p><i>DEFAULT</i>: &quot;[SIGINT, SIGQUIT, SIGTERM, SIGKILL]&quot;</p> </dd> 
<dt>&quot;grace_period&quot;</dt> 
<dd>This specifies a time, in seconds, between the shifting of each signal in the &quot;siglist&quot; parameter above. <p>In other words, &quot;proc_terminate&quot; will wait $grace_period seconds after sending each signal in &quot;siglist&quot;. Thereafter the signal is removed, and the next signal is attempted.</p> <p>Currently, if you wish to have controlled signal wait times, you can simply insert a signal more than once into &quot;siglist&quot;</p> <p><i>DEFAULT</i>: 0.75</p> </dd> 
<dt>&quot;interval&quot;</dt> 
<dd>This is the loop interval. The loop will sleep for ever &quot;interval&quot; seconds. You probably shouldn't need to modify this <p><i>DEFAULT</i>: 0.25</p> </dd>
</dl>
<p>When called in a scalar context, returns true on sucess, and false otherwise.</p>
<p>When called in list context, returns a list of the PIDS <b>NOT</b> killed.</p> <h3>OO Interface</h3>
<p>This exists mainly to provide compatibility for event loops. While &quot;proc_terminate&quot; loops internally, event loops will generally have timer functions which will call within a given interval.</p>
<p>In the OO interface, one instantiates a &quot;Proc::Terminator::Batch&quot; object which contains information about the PIDs the user wishes to kill, as well as the signal list (in fact, &quot;proc_terminate&quot; is a wrapper around this interface)</p>
<p><i>Proc::Terminator::Batch methods</i></p>
<p>Proc::Terminator::Batch-&gt;with_pids($pids,$options)</p>
<p>Creates a new &quot;Proc::Terminator::Batch&quot;. The arguments are exactly the same as that for proc_terminate.</p>
<p>Since this module does not actually loop or sleep on anything, it is important to ensure that the &quot;grace_period&quot; and &quot;max_wait&quot; options are set appropriately.</p>
<p>In a traditional scenario, a timer would be associated with this object which would fire every &quot;grace_period&quot; seconds.</p>
<p>$batch-&gt;<b>loop_once()</b></p>
<p>Iterates once over all remaining processes which have not yet been killed, and try to kill them.</p>
<p>Returns a true value if processes still remain which may be killed, and a false value if there is nothing else to do for this batch.</p>
<p>More specifically, if all processes have been killed successfully, this function returns 0. If there are still processes which are alive (but cannot be killed due to the signal stack being empty, or another error), then &quot;undef&quot; is returned.</p>
<p>$batch-&gt;badprocs</p>
<p>Returns a reference to an array of &quot;Proc::Terminator::Ctx&quot; objects which were not successfully terminated. The Ctx object is a simple container. Its API fields are as follows:</p>
<dl> 
<dt>pid</dt> 
<dd>The numeric PID of the process</dd> 
<dt>siglist</dt> 
<dd>A reference to an array of remaining signals which would have been sent to this process</dd> 
<dt>error</dt> 
<dd>This is the captured value of $! at the time the error occured (if any). If this is empty, then most likely the process did not respond to any signals in the signal list.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)</p>
<p><b><a href="/docs/linux/man/2-kill/">kill</a></b>(2)</p>
<p>Perl's kill</p> <h2>AUTHOR &amp; COPYRIGHT</h2>
<p>Copyright (C) 2012 M. Nunberg</p>
<p>You may use and distribute this software under the same terms and conditions as Perl itself.</p>
