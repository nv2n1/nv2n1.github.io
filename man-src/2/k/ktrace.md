---
title: "ktrace(2)"
name: "ktrace"
section: "2"
letter: "k"
url: "/docs/linux/man/2-ktrace/"
description: "ktrace – process tracing"
---

<p><code>ktrace</code> – process tracing</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/param.h&gt;
#include &lt;sys/time.h&gt;
#include &lt;sys/uio.h&gt;
#include &lt;sys/ktrace.h&gt;
int
ktrace(const char *tracefile, int ops, int trpoints, int pid);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ktrace</code>() system call enables or disables tracing of one or more processes. Users may only trace their own processes. Only the super-user can trace setuid or setgid programs.</p>
<p>The <var>tracefile</var> argument gives the pathname of the file to be used for tracing. The file must exist and be a regular file writable by the calling process. All trace records are always appended to the file, so the file must be truncated to zero length to discard previous trace data. If tracing points are being disabled (see KTROP_CLEAR below), <var>tracefile</var> may be NULL.</p>
<p>The <var>ops</var> argument specifies the requested ktrace operation. The defined operations are:</p>
<table> <tr> <td>KTROP_SET</td> <td>Enable trace points specified in <var>trpoints</var>.</td> </tr> <tr> <td>KTROP_CLEAR</td> <td>Disable trace points specified in <var>trpoints</var>.</td> </tr> <tr> <td>KTROP_CLEARFILE</td> <td>Stop all tracing.</td> </tr> <tr> <td>KTRFLAG_DESCEND</td> <td>The tracing change should apply to the specified process and all its current children.</td> </tr>
</table>
<p>The <var>trpoints</var> argument specifies the trace points of interest. The defined trace points are:</p>
<table> <tr> <td>KTRFAC_SYSCALL</td> <td>Trace system calls.</td> </tr> <tr> <td>KTRFAC_SYSRET</td> <td>Trace return values from system calls.</td> </tr> <tr> <td>KTRFAC_NAMEI</td> <td>Trace name lookup operations.</td> </tr> <tr> <td>KTRFAC_GENIO</td> <td>Trace all I/O (note that this option can generate much output).</td> </tr> <tr> <td>KTRFAC_PSIG</td> <td>Trace posted signals.</td> </tr> <tr> <td>KTRFAC_CSW</td> <td>Trace context switch points.</td> </tr> <tr> <td>KTRFAC_USER</td> <td>Trace application-specific events.</td> </tr> <tr> <td>KTRFAC_STRUCT</td> <td>Trace certain data structures.</td> </tr> <tr> <td>KTRFAC_SYSCTL</td> <td>Trace sysctls.</td> </tr> <tr> <td>KTRFAC_PROCCTOR</td> <td>Trace process construction.</td> </tr> <tr> <td>KTRFAC_PROCDTOR</td> <td>Trace process destruction.</td> </tr> <tr> <td>KTRFAC_CAPFAIL</td> <td>Trace capability failures.</td> </tr> <tr> <td>KTRFAC_FAULT</td> <td>Trace page faults.</td> </tr> <tr> <td>KTRFAC_FAULTEND</td> <td>Trace the end of page faults.</td> </tr> <tr> <td>KTRFAC_INHERIT</td> <td>Inherit tracing to future children.</td> </tr>
</table>
<p>Each tracing event outputs a record composed of a generic header followed by a trace point specific structure. The generic header is:</p> <pre>struct ktr_header {
	int		ktr_len;		/* length of buf */
	short		ktr_type;		/* trace record type */
	pid_t		ktr_pid;		/* process id */
	char		ktr_comm[MAXCOMLEN+1];	/* command name */
	struct timeval	ktr_time;		/* timestamp */
	intptr_t	ktr_tid;		/* was ktr_buffer */
};</pre> <p>The <var>ktr_len</var> field specifies the length of the <var>ktr_type</var> data that follows this header. The <var>ktr_pid</var> and <var>ktr_comm</var> fields specify the process and command generating the record. The <var>ktr_time</var> field gives the time (with microsecond resolution) that the record was generated. The <var>ktr_tid</var> field holds a thread id.</p>
<p>The generic header is followed by <var>ktr_len</var> bytes of a <var>ktr_type</var> record. The type specific records are defined in the <code>&lt;sys/ktrace.h&gt;</code> include file.</p> <h2>SYSCTL TUNABLES</h2>
<p>The following <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) tunables influence the behaviour of <code>ktrace</code>():</p>
<dl> 
<dt><var>kern.ktrace.geniosize</var></dt> 
<dd>bounds the amount of data a traced I/O request will log to the trace file.</dd> 
<dt><var>kern.ktrace.request_pool</var></dt> 
<dd>bounds the number of trace events being logged at a time.</dd>
</dl>
<p>Sysctl tunables that control process debuggability (as determined by p_candebug(9)) also affect the operation of <code>ktrace</code>().</p> <h2>RETURN VALUES</h2>
<p>The <code>ktrace</code>() function returns the value 0 if successful; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>ktrace</code>() system call will fail if:</p>
<dl> 
<dt>[<code>ENOTDIR</code>]</dt> 
<dd>A component of the path prefix is not a directory.</dd> 
<dt>[<code>ENAMETOOLONG</code>]</dt> 
<dd>A component of a pathname exceeded 255 characters, or an entire path name exceeded 1023 characters.</dd> 
<dt>[<code>ENOENT</code>]</dt> 
<dd>The named tracefile does not exist.</dd> 
<dt>[<code>EACCES</code>]</dt> 
<dd>Search permission is denied for a component of the path prefix.</dd> 
<dt>[<code>ELOOP</code>]</dt> 
<dd>Too many symbolic links were encountered in translating the pathname.</dd> 
<dt>[<code>EIO</code>]</dt> 
<dd>An I/O error occurred while reading from or writing to the file system.</dd> 
<dt>[<code>EINTEGRITY</code>]</dt> 
<dd>Corrupted data was detected while reading from the file system.</dd> 
<dt>[<code>ENOSYS</code>]</dt> 
<dd>The kernel was not compiled with <code>ktrace</code> support.</dd>
</dl>
<p>A thread may be unable to log one or more tracing events due to a temporary shortage of resources. This condition is remembered by the kernel, and the next tracing request that succeeds will have the flag <code>KTR_DROP</code> set in its <var>ktr_type</var> field.</p> <h2>SEE ALSO</h2>
<p>kdump(1), ktrace(1), utrace(2), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8), p_candebug(9)</p> <h2>HISTORY</h2>
<p>The <code>ktrace</code>() system call first appeared in 4.4BSD.</p>
