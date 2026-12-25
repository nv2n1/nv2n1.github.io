---
title: "tcl_detachpids(3)"
name: "tcl_detachpids"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_detachpids/"
description: "Tcl_DetachPids, Tcl_ReapDetachedProcs, Tcl_WaitPid – manage child processes in background"
---

<pre></pre> <h2>NAME</h2>
<p>Tcl_DetachPids, Tcl_ReapDetachedProcs, Tcl_WaitPid - manage child processes in background</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
Tcl_DetachPids(numPids, pidPtr)
Tcl_ReapDetachedProcs()
Tcl_Pid
Tcl_WaitPid(pid, statusPtr, options)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>int <i>numPids</i> (in)</dt> 
<dd>Number of process ids contained in the array pointed to by <i>pidPtr</i>.</dd> 
<dt>int <i>*pidPtr</i> (in)</dt> 
<dd>Address of array containing <i>numPids</i> process ids.</dd> 
<dt>Tcl_Pid <i>pid</i> (in)</dt> 
<dd>The id of the process (pipe) to wait for.</dd> 
<dt>int <i>*statusPtr</i> (out)</dt> 
<dd>The result of waiting on a process (pipe). Either 0 or ECHILD.</dd> 
<dt>int <i>options</i> (in)</dt> 
<dd>The options controlling the wait. WNOHANG specifies not to wait when checking the process. <pre>    </pre> </dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tcl_DetachPids</b> and <b>Tcl_ReapDetachedProcs</b> provide a mechanism for managing subprocesses that are running in background. These procedures are needed because the parent of a process must eventually invoke the <b>waitpid</b> kernel call (or one of a few other similar kernel calls) to wait for the child to exit. Until the parent waits for the child, the child's state cannot be completely reclaimed by the system. If a parent continually creates children and doesn't wait on them, the system's process table will eventually overflow, even if all the children have exited.</p>
<p><b>Tcl_DetachPids</b> may be called to ask Tcl to take responsibility for one or more processes whose process ids are contained in the <i>pidPtr</i> array passed as argument. The caller presumably has started these processes running in background and does not want to have to deal with them again.</p>
<p><b>Tcl_ReapDetachedProcs</b> invokes the <b>waitpid</b> kernel call on each of the background processes so that its state can be cleaned up if it has exited. If the process has not exited yet, <b>Tcl_ReapDetachedProcs</b> does not wait for it to exit; it will check again the next time it is invoked. Tcl automatically calls <b>Tcl_ReapDetachedProcs</b> each time the <b>exec</b> command is executed, so in most cases it is not necessary for any code outside of Tcl to invoke <b>Tcl_ReapDetachedProcs</b>. However, if you call <b>Tcl_DetachPids</b> in situations where the <b>exec</b> command may never get executed, you may wish to call <b>Tcl_ReapDetachedProcs</b> from time to time so that background processes can be cleaned up.</p>
<p><b>Tcl_WaitPid</b> is a thin wrapper around the facilities provided by the operating system to wait on the end of a spawned process and to check a whether spawned process is still running. It is used by <b>Tcl_ReapDetachedProcs</b> and the channel system to portably access the operating system.</p>
 <h2>KEYWORDS</h2>
<p>background, child, detach, process, wait</p>
