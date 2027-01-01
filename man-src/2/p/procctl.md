---
title: "procctl(2)"
name: "procctl"
section: "2"
letter: "p"
url: "/docs/linux/man/2-procctl/"
description: "procctl – control processes"
---

<p><code>procctl</code> – control processes</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/procctl.h&gt;
int
procctl(idtype_t idtype, id_t id, int cmd, void *data);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>procctl</code>() system call provides for control over processes. The <var>idtype</var> and <var>id</var> arguments specify the set of processes to control. If multiple processes match the identifier, <code>procctl</code> will make a “best effort” to control as many of the selected processes as possible. An error is only returned if no selected processes successfully complete the request. The following identifier types are supported:</p>
<dl> 
<dt><code>P_PID</code></dt> 
<dd>Control the process with the process ID <var>id</var>.</dd> 
<dt><code>P_PGID</code></dt> 
<dd>Control processes belonging to the process group with the ID <var>id</var>.</dd>
</dl>
<p>The control request to perform is specified by the <var>cmd</var> argument. The following commands are supported:</p>
<dl> 
<dt><code>PROC_ASLR_CTL</code></dt> 
<dd>Controls the Address Space Layout Randomization (ASLR) in the program images created by <a href="/docs/linux/man/2-execve/">execve</a>(2) in the specified process or its descendants that did not changed the control nor modified it by other means. The <var>data</var> parameter must point to the integer variable holding one of the following values: <dl> 
<dt><code>PROC_ASLR_FORCE_ENABLE</code></dt> 
<dd>Request that ASLR is enabled after execution, even if it is disabled system-wide. The image flag and set-uid might prevent ASLR enablement still.</dd> 
<dt><code>PROC_ASLR_FORCE_DISABLE</code></dt> 
<dd>Request that ASLR is disabled after execution. Same notes as for <code>PROC_ASLR_FORCE_ENABLE</code> apply.</dd> 
<dt><code>PROC_ASLR_NOFORCE</code></dt> 
<dd>Use system-wide configured policy for ASLR.</dd> </dl> </dd> 
<dt><code>PROC_ASLR_STATUS</code></dt> 
<dd>Returns the current status of ASLR enablement for the target process. The <var>data</var> parameter must point to the integer variable, where one of the following values is written: <dl> 
<dt><code>PROC_ASLR_FORCE_ENABLE</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>PROC_ASLR_FORCE_DISABLE</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>PROC_ASLR_NOFORCE</code></dt> <dd style="width: auto;"> </dd> </dl> <p>If the currently executed image in the process itself has ASLR enabled, the <code>PROC_ASLR_ACTIVE</code> flag is or-ed with the value listed above.</p> </dd> 
<dt><code>PROC_SPROTECT</code></dt> 
<dd>Set process protection state. This is used to mark a process as protected from being killed if the system exhausts the available memory and swap. The <var>data</var> parameter must point to an integer containing an operation and zero or more optional flags. The following operations are supported: <dl> 
<dt><code>PPROT_SET</code></dt> 
<dd>Mark the selected processes as protected.</dd> 
<dt><code>PPROT_CLEAR</code></dt> 
<dd>Clear the protected state of selected processes.</dd> </dl> <p>The following optional flags are supported:</p> <dl> 
<dt><code>PPROT_DESCEND</code></dt> 
<dd>Apply the requested operation to all child processes of each selected process in addition to each selected process.</dd> 
<dt><code>PPROT_INHERIT</code></dt> 
<dd>When used with <code>PPROT_SET</code>, mark all future child processes of each selected process as protected. Future child processes will also mark all of their future child processes.</dd> </dl> </dd> 
<dt><code>PROC_REAP_ACQUIRE</code></dt> 
<dd>Acquires the reaper status for the current process. Reaper status means that children orphaned by the reaper's descendants that were forked after the acquisition of reaper status are reparented to the reaper process. After system initialization, <a href="/docs/linux/man/8-init/">init</a>(8) is the default reaper.</dd> 
<dt><code>PROC_REAP_RELEASE</code></dt> 
<dd>Release the reaper state for the current process. The reaper of the current process becomes the new reaper of the current process's descendants.</dd> 
<dt><code>PROC_REAP_STATUS</code></dt> 
<dd>Provides information about the reaper of the specified process, or the process itself when it is a reaper. The <var>data</var> argument must point to a <var>procctl_reaper_status</var> structure which is filled in by the syscall on successful return. <pre>struct procctl_reaper_status {
	u_int	rs_flags;
	u_int	rs_children;
	u_int	rs_descendants;
	pid_t	rs_reaper;
	pid_t	rs_pid;
};</pre> The <var>rs_flags</var> may have the following flags returned: <dl> 
<dt><code>REAPER_STATUS_OWNED</code></dt> 
<dd>The specified process has acquired reaper status and has not released it. When the flag is returned, the specified process <var>id</var>, pid, identifies the reaper, otherwise the <var>rs_reaper</var> field of the structure is set to the pid of the reaper for the specified process id.</dd> 
<dt><code>REAPER_STATUS_REALINIT</code></dt> 
<dd>The specified process is the root of the reaper tree, i.e., <a href="/docs/linux/man/8-init/">init</a>(8).</dd> </dl> <p>The <var>rs_children</var> field returns the number of children of the reaper among the descendants. It is possible to have a child whose reaper is not the specified process, since the reaper for any existing children is not reset on the <code>PROC_REAP_ACQUIRE</code> operation. The <var>rs_descendants</var> field returns the total number of descendants of the reaper(s), not counting descendants of the reaper in the subtree. The <var>rs_reaper</var> field returns the reaper pid. The <var>rs_pid</var> returns the pid of one reaper child if there are any descendants.</p> </dd> 
<dt><code>PROC_REAP_GETPIDS</code></dt> 
<dd>Queries the list of descendants of the reaper of the specified process. The request takes a pointer to a <var>procctl_reaper_pids</var> structure in the <var>data</var> parameter. <pre>struct procctl_reaper_pids {
	u_int	rp_count;
	struct procctl_reaper_pidinfo *rp_pids;
};</pre> When called, the <var>rp_pids</var> field must point to an array of <var>procctl_reaper_pidinfo</var> structures, to be filled in on return, and the <var>rp_count</var> field must specify the size of the array, into which no more than <var>rp_count</var> elements will be filled in by the kernel. <p>The <var>struct procctl_reaper_pidinfo</var> structure provides some information about one of the reaper's descendants. Note that for a descendant that is not a child, it may be incorrectly identified because of a race in which the original child process exited and the exited process's pid was reused for an unrelated process.</p> <pre>struct procctl_reaper_pidinfo {
	pid_t	pi_pid;
	pid_t	pi_subtree;
	u_int	pi_flags;
};</pre> The <var>pi_pid</var> field is the process id of the descendant. The <var>pi_subtree</var> field provides the pid of the child of the reaper, which is the (grand-)parent of the process. The <var>pi_flags</var> field returns the following flags, further describing the descendant: <dl> 
<dt><code>REAPER_PIDINFO_VALID</code></dt> 
<dd>Set to indicate that the <var>procctl_reaper_pidinfo</var> structure was filled in by the kernel. Zero-filling the <var>rp_pids</var> array and testing the <code>REAPER_PIDINFO_VALID</code> flag allows the caller to detect the end of the returned array.</dd> 
<dt><code>REAPER_PIDINFO_CHILD</code></dt> 
<dd>The <var>pi_pid</var> field identifies the direct child of the reaper.</dd> 
<dt><code>REAPER_PIDINFO_REAPER</code></dt> 
<dd>The reported process is itself a reaper. The descendants of the subordinate reaper are not reported.</dd> </dl> </dd> 
<dt><code>PROC_REAP_KILL</code></dt> 
<dd>Request to deliver a signal to some subset of the descendants of the reaper. The <var>data</var> parameter must point to a <var>procctl_reaper_kill</var> structure, which is used both for parameters and status return. <pre>struct procctl_reaper_kill {
	int	rk_sig;
	u_int	rk_flags;
	pid_t	rk_subtree;
	u_int	rk_killed;
	pid_t	rk_fpid;
};</pre> The <var>rk_sig</var> field specifies the signal to be delivered. Zero is not a valid signal number, unlike for <a href="/docs/linux/man/2-kill/">kill</a>(2). The <var>rk_flags</var> field further directs the operation. It is or-ed from the following flags: <dl> 
<dt><code>REAPER_KILL_CHILDREN</code></dt> 
<dd>Deliver the specified signal only to direct children of the reaper.</dd> 
<dt><code>REAPER_KILL_SUBTREE</code></dt> 
<dd>Deliver the specified signal only to descendants that were forked by the direct child with pid specified in the <var>rk_subtree</var> field.</dd> </dl> If neither the <code>REAPER_KILL_CHILDREN</code> nor the <code>REAPER_KILL_SUBTREE</code> flags are specified, all current descendants of the reaper are signalled. <p>If a signal was delivered to any process, the return value from the request is zero. In this case, the <var>rk_killed</var> field identifies the number of processes signalled. The <var>rk_fpid</var> field is set to the pid of the first process for which signal delivery failed, e.g., due to permission problems. If no such process exists, the <var>rk_fpid</var> field is set to -1.</p> </dd> 
<dt><code>PROC_TRACE_CTL</code></dt> 
<dd>Enable or disable tracing of the specified process(es), according to the value of the integer argument. Tracing includes attachment to the process using the <a href="/docs/linux/man/2-ptrace/">ptrace</a>(2) and ktrace(2), debugging sysctls, hwpmc(4), <a href="/docs/linux/man/1-dtrace/">dtrace</a>(1), and core dumping. Possible values for the <var>data</var> argument are: <dl> 
<dt><code>PROC_TRACE_CTL_ENABLE</code></dt> 
<dd>Enable tracing, after it was disabled by <code>PROC_TRACE_CTL_DISABLE</code>. Only allowed for self.</dd> 
<dt><code>PROC_TRACE_CTL_DISABLE</code></dt> 
<dd>Disable tracing for the specified process. Tracing is re-enabled when the process changes the executing program with the <a href="/docs/linux/man/2-execve/">execve</a>(2) syscall. A child inherits the trace settings from the parent on <a href="/docs/linux/man/2-fork/">fork</a>(2).</dd> 
<dt><code>PROC_TRACE_CTL_DISABLE_EXEC</code></dt> 
<dd>Same as <code>PROC_TRACE_CTL_DISABLE</code>, but the setting persists for the process even after <a href="/docs/linux/man/2-execve/">execve</a>(2).</dd> </dl> </dd> 
<dt><code>PROC_TRACE_STATUS</code></dt> 
<dd>Returns the current tracing status for the specified process in the integer variable pointed to by <var>data</var>. If tracing is disabled, <var>data</var> is set to -1. If tracing is enabled, but no debugger is attached by the <a href="/docs/linux/man/2-ptrace/">ptrace</a>(2) syscall, <var>data</var> is set to 0. If a debugger is attached, <var>data</var> is set to the pid of the debugger process.</dd> 
<dt><code>PROC_TRAPCAP_CTL</code></dt> 
<dd>Controls the capability mode sandbox actions for the specified sandboxed processes, on a return from any syscall which gives either a <code>ENOTCAPABLE</code> or <code>ECAPMODE</code> error. If the control is enabled, such errors from the syscalls cause delivery of the synchronous <code>SIGTRAP</code> signal to the thread immediately before returning from the syscalls. <p>Possible values for the <var>data</var> argument are:</p> <dl> 
<dt><code>PROC_TRAPCAP_CTL_ENABLE</code></dt> 
<dd>Enable the <code>SIGTRAP</code> signal delivery on capability mode access violations. The enabled mode is inherited by the children of the process, and is kept after fexecve(2) calls.</dd> 
<dt><code>PROC_TRAPCAP_CTL_DISABLE</code></dt> 
<dd>Disable the signal delivery on capability mode access violations. Note that the global sysctl <code>kern.trap_enotcap</code> might still cause the signal to be delivered. See capsicum(4).</dd> </dl> <p>On signal delivery, the <var>si_errno</var> member of the <var>siginfo</var> signal handler parameter is set to the syscall error value, and the <var>si_code</var> member is set to <code>TRAP_CAP</code>.</p> <p>See capsicum(4) for more information about the capability mode.</p> </dd> 
<dt><code>PROC_TRAPCAP_STATUS</code></dt> 
<dd>Return the current status of signalling capability mode access violations for the specified process. The integer value pointed to by the <var>data</var> argument is set to the <code>PROC_TRAPCAP_CTL_ENABLE</code> value if the process control enables signal delivery, and to <code>PROC_TRAPCAP_CTL_DISABLE</code> otherwise. <p>See the note about sysctl <code>kern.trap_enotcap</code> above, which gives independent global control of signal delivery.</p> </dd> 
<dt><code>PROC_PDEATHSIG_CTL</code></dt> 
<dd>Request the delivery of a signal when the parent of the calling process exits. <var>idtype</var> must be <code>P_PID</code> and <var>id</var> must be the either caller's pid or zero, with no difference in effect. The value is cleared for child processes and when executing set-user-ID or set-group-ID binaries. <var>arg</var> must point to a value of type <var>int</var> indicating the signal that should be delivered to the caller. Use zero to cancel a previously requested signal delivery.</dd> 
<dt><code>PROC_PDEATHSIG_STATUS</code></dt> 
<dd>Query the current signal number that will be delivered when the parent of the calling process exits. <var>idtype</var> must be <code>P_PID</code> and <var>id</var> must be the either caller's pid or zero, with no difference in effect. <var>arg</var> must point to a memory location that can hold a value of type <var>int</var>. If signal delivery has not been requested, it will contain zero on return.</dd> 
<dt><code>PROC_STACKGAP_CTL</code></dt> 
<dd>Controls the stack gaps in the specified process. A stack gap is the part of the growth area for a <code>MAP_STACK</code> mapped region that is reserved and never filled by memory. Instead, the process is guaranteed to receive a <code>SIGSEGV</code> signal on accessing pages in the gap. Gaps protect against stack overflow corrupting memory adjacent to the stack. <p>The <var>data</var> argument must point to an integer variable containing flags. The following flags are allowed:</p> <dl> 
<dt><code>PROC_STACKGAP_ENABLE</code></dt> 
<dd>This flag is only accepted for consistency with <code>PROC_STACKGAP_STATUS</code>. If stack gaps are enabled, the flag is ignored. If disabled, the flag causes an <code>EINVAL</code> error to be returned. After gaps are disabled in a process, they can only be re-enabled when an <a href="/docs/linux/man/2-execve/">execve</a>(2) is performed.</dd> 
<dt><code>PROC_STACKGAP_DISABLE</code></dt> 
<dd>Disable stack gaps for the process. For existing stacks, the gap is no longer a reserved part of the growth area and can be filled by memory on access.</dd> 
<dt><code>PROC_STACKGAP_ENABLE_EXEC</code></dt> 
<dd>Enable stack gaps for programs started after an <a href="/docs/linux/man/2-execve/">execve</a>(2) by the specified process.</dd> 
<dt><code>PROC_STACKGAP_DISABLE_EXEC</code></dt> 
<dd>Inherit disabled stack gaps state after <a href="/docs/linux/man/2-execve/">execve</a>(2). In other words, if the currently executing program has stack gaps disabled, they are kept disabled on exec. If gaps were enabled, they are kept enabled after exec.</dd> </dl> <p>The stack gap state is inherited from the parent on <a href="/docs/linux/man/2-fork/">fork</a>(2).</p> </dd> 
<dt><code>PROC_STACKGAP_STATUS</code></dt> 
<dd>Returns the current stack gap state for the specified process. <var>data</var> must point to an integer variable, which is used to return a bitmask consisting of the following flags: <dl> 
<dt><code>PROC_STACKGAP_ENABLE</code></dt> 
<dd>Stack gaps are enabled.</dd> 
<dt><code>PROC_STACKGAP_DISABLE</code></dt> 
<dd>Stack gaps are disabled.</dd> 
<dt><code>PROC_STACKGAP_ENABLE_EXEC</code></dt> 
<dd>Stack gaps are enabled in the process after <a href="/docs/linux/man/2-execve/">execve</a>(2).</dd> 
<dt><code>PROC_STACKGAP_DISABLE_EXEC</code></dt> 
<dd>Stack gaps are disabled in the process after <a href="/docs/linux/man/2-execve/">execve</a>(2).</dd> </dl> </dd>
</dl> <h2>x86 MACHINE-SPECIFIC REQUESTS</h2>
<dl> 
<dt><code>PROC_KPTI_CTL</code></dt> 
<dd>AMD64 only. Controls the Kernel Page Table Isolation (KPTI) option for the children of the specified process. For the command to work, the <var>vm.pmap.kpti</var> tunable must be enabled on boot. It is not possible to change the KPTI setting for a running process, except at the <a href="/docs/linux/man/2-execve/">execve</a>(2), where the address space is reinitialized. <p>The <var>data</var> parameter must point to an integer variable containing one of the following commands:</p> <dl> 
<dt><code>PROC_KPTI_CTL_ENABLE_ON_EXEC</code></dt> 
<dd>Enable KPTI after <a href="/docs/linux/man/2-execve/">execve</a>(2).</dd> 
<dt><code>PROC_KPTI_CTL_DISABLE_ON_EXEC</code></dt> 
<dd>Disable KPTI after <a href="/docs/linux/man/2-execve/">execve</a>(2). Only root or a process having the <var>PRIV_IO</var> privilege might use this option.</dd> </dl> </dd> 
<dt><code>PROC_KPTI_STATUS</code></dt> 
<dd>Returns the current KPTI status for the specified process. <var>data must point to the integer variable, which returns the</var> following statuses: <dl> 
<dt><code>PROC_KPTI_CTL_ENABLE_ON_EXEC</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>PROC_KPTI_CTL_DISABLE_ON_EXEC</code></dt> <dd style="width: auto;"> </dd> </dl> <p>The status is or-ed with the <var>PROC_KPTI_STATUS_ACTIVE</var> in case KPTI is active for the current address space of the process.</p> </dd>
</dl> <h2>NOTES</h2>
<p>Disabling tracing on a process should not be considered a security feature, as it is bypassable both by the kernel and privileged processes, and via other system mechanisms. As such, it should not be utilized to reliably protect cryptographic keying material or other confidential data.</p> <h2>RETURN VALUES</h2>
<p>If an error occurs, a value of -1 is returned and <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>procctl</code>() system call will fail if:</p>
<dl> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>The <var>arg</var> parameter points outside the process's allocated address space.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The <var>cmd</var> argument specifies an unsupported command. <p>The <var>idtype</var> argument specifies an unsupported identifier type.</p> </dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>The calling process does not have permission to perform the requested operation on any of the selected processes.</dd> 
<dt>[<code>ESRCH</code>]</dt> 
<dd>No processes matched the requested <var>idtype</var> and <var>id</var>.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>An invalid operation or flag was passed in <var>arg</var> for a <code>PROC_SPROTECT</code> command.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>The <var>idtype</var> argument is not equal to <code>P_PID</code>, or <var>id</var> is not equal to the pid of the calling process, for <code>PROC_REAP_ACQUIRE</code> or <code>PROC_REAP_RELEASE</code> requests.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>Invalid or undefined flags were passed to a <code>PROC_REAP_KILL</code> request.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>An invalid or zero signal number was requested for a <code>PROC_REAP_KILL</code> request.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The <code>PROC_REAP_RELEASE</code> request was issued by the <a href="/docs/linux/man/8-init/">init</a>(8) process.</dd> 
<dt>[<code>EBUSY</code>]</dt> 
<dd>The <code>PROC_REAP_ACQUIRE</code> request was issued by a process that had already acquired reaper status and has not yet released it.</dd> 
<dt>[<code>EBUSY</code>]</dt> 
<dd>The <code>PROC_TRACE_CTL</code> request was issued for a process already being traced.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>The <code>PROC_TRACE_CTL</code> request to re-enable tracing of the process (<code>PROC_TRACE_CTL_ENABLE</code>), or to disable persistence of <code>PROC_TRACE_CTL_DISABLE</code> on <a href="/docs/linux/man/2-execve/">execve</a>(2) was issued for a non-current process.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The value of the integer <var>data</var> parameter for the <code>PROC_TRACE_CTL</code> or <code>PROC_TRAPCAP_CTL</code> request is invalid.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The <code>PROC_PDEATHSIG_CTL</code> or <code>PROC_PDEATHSIG_STATUS</code> request referenced an unsupported <var>id</var>, <var>idtype</var> or invalid signal number.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-dtrace/">dtrace</a>(1), cap_enter(2), <a href="/docs/linux/man/2-kill/">kill</a>(2), ktrace(2), <a href="/docs/linux/man/2-ptrace/">ptrace</a>(2), <a href="/docs/linux/man/2-wait/">wait</a>(2), capsicum(4), hwpmc(4), <a href="/docs/linux/man/8-init/">init</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>procctl</code>() function appeared in FreeBSD 10.0.</p>
<p>The reaper facility is based on a similar feature of Linux and DragonflyBSD, and first appeared in FreeBSD 10.2.</p>
<p>The <code>PROC_PDEATHSIG_CTL</code> facility is based on the prctl(PR_SET_PDEATHSIG, ...) feature of Linux, and first appeared in FreeBSD 11.2.</p>
<p>The ASLR support was added to system for the checklists compliance in FreeBSD 13.0.</p>
