---
title: "thr_new(2)"
name: "thr_new"
section: "2"
letter: "t"
url: "/docs/linux/man/2-thr_new/"
description: "thr_new – create new thread of execution"
---

<p><code>thr_new</code> – create new thread of execution</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/thr.h&gt;
int
thr_new(struct thr_param *param, int param_size);</code></pre><h2>DESCRIPTION</h2>
<p>This function is intended for implementing threading. Normal applications should call <a href="/docs/linux/man/3-pthread_create/">pthread_create</a>(3) instead.</p>
<p>The <code>thr_new</code>() system call creates a new kernel-scheduled thread of execution in the context of the current process. The newly created thread shares all attributes of the process with the existing kernel-scheduled threads in the process, but has private processor execution state. The machine context for the new thread is copied from the creating thread's context, including coprocessor state. FPU state and specific machine registers are excluded from the copy. These are set according to ABI requirements and syscall parameters. The FPU state for the new thread is reinitialized to clean.</p>
<p>The <var>param</var> structure supplies parameters affecting the thread creation. The structure is defined in the <code>&lt;sys/thr.h&gt;</code> header as follows</p> <pre>struct thr_param {
    void          (*start_func)(void *);
    void          *arg;
    char          *stack_base;
    size_t        stack_size;
    char          *tls_base;
    size_t        tls_size;
    long          *child_tid;
    long          *parent_tid;
    int           flags;
    struct rtprio *rtp;
};</pre><p>and contains the following fields:</p><dl> 
<dt><var>start_func</var></dt> 
<dd>Pointer to the thread entry function. The kernel arranges for the new thread to start executing the function upon the first return to userspace.</dd> 
<dt><var>arg</var></dt> 
<dd>Opaque argument supplied to the entry function.</dd> 
<dt><var>stack_base</var></dt> 
<dd>Stack base address. The stack must be allocated by the caller. On some architectures, the ABI might require that the system put information on the stack to ensure the execution environment for <var>start_func</var>.</dd> 
<dt><var>stack_size</var></dt> 
<dd>Stack size.</dd> 
<dt><var>tls_base</var></dt> 
<dd>TLS base address. The value of TLS base is loaded into the ABI-defined machine register in the new thread context.</dd> 
<dt><var>tls_size</var></dt> 
<dd>TLS size.</dd> 
<dt><var>child_tid</var></dt> 
<dd>Address to store the new thread identifier, for the child's use.</dd> 
<dt><var>parent_tid</var></dt> 
<dd>Address to store the new thread identifier, for the parent's use. <p>Both <var>child_tid</var> and <var>parent_tid</var> are provided, with the intent that <var>child_tid</var> is used by the new thread to get its thread identifier without issuing the thr_self(2) syscall, while <var>parent_tid</var> is used by the thread creator. The latter is separate from <var>child_tid</var> because the new thread might exit and free its thread data before the parent has a chance to execute far enough to access it.</p> </dd> 
<dt><var>flags</var></dt> 
<dd>Thread creation flags. The <var>flags</var> member may specify the following flags: <dl> 
<dt><code>THR_SUSPENDED</code></dt> 
<dd>Create the new thread in the suspended state. The flag is not currently implemented.</dd> 
<dt><code>THR_SYSTEM_SCOPE</code></dt> 
<dd>Create the system scope thread. The flag is not currently implemented.</dd> </dl> </dd> 
<dt><var>rtp</var></dt> 
<dd>Real-time scheduling priority for the new thread. May be <code>NULL</code> to inherit the priority from the creating thread.</dd>
</dl>
<p>The <var>param_size</var> argument should be set to the size of the <var>param</var> structure.</p>
<p>After the first successful creation of an additional thread, the process is marked by the kernel as multi-threaded. In particular, the <code>P_HADTHREADS</code> flag is set in the process' <code>p_flag</code> (visible in the <a href="/docs/linux/man/1-ps/">ps</a>(1) output), and several operations are executed in multi-threaded mode. For instance, the <a href="/docs/linux/man/2-execve/">execve</a>(2) system call terminates all threads but the calling one on successful execution.</p> <h2>RETURN VALUES</h2>
<p>If successful, <code>thr_new</code>() will return zero, otherwise -1 is returned, and <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>thr_new</code>() operation returns the following errors:</p>
<dl> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>The memory pointed to by the <var>param</var> argument is not valid.</dd> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>The memory pointed to by the <var>param</var> structure <var>child_tid</var>, <var>parent_tid</var> or <var>rtp</var> arguments is not valid.</dd> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>The specified stack base is invalid, or the kernel was unable to put required initial data on the stack.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The <var>param_size</var> argument specifies a negative value, or the value is greater than the largest <var>struct param</var> size the kernel can interpret.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The <var>rtp</var> member is not <code>NULL</code> and specifies invalid scheduling parameters.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The specified TLS base is invalid.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>The caller does not have permission to set the scheduling parameters or scheduling policy.</dd> 
<dt>[<code>EPROCLIM</code>]</dt> 
<dd>Creation of the new thread would exceed the <code>RACCT_NTHR</code> limit, see racct(2).</dd> 
<dt>[<code>EPROCLIM</code>]</dt> 
<dd>Creation of the new thread would exceed the <code>kern.threads.max_threads_per_proc</code> <a href="/docs/linux/man/2-sysctl/">sysctl</a>(2) limit.</dd> 
<dt>[<code>ENOMEM</code>]</dt> 
<dd>There was not enough kernel memory to allocate the new thread structures.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ps/">ps</a>(1), <a href="/docs/linux/man/2-execve/">execve</a>(2), racct(2), thr_exit(2), thr_kill(2), thr_kill2(2), thr_self(2), thr_set_name(2), _umtx_op(2), <a href="/docs/linux/man/3-pthread_create/">pthread_create</a>(3)</p> <h2>STANDARDS</h2>
<p>The <code>thr_new</code>() system call is non-standard and is used by the 1:1 Threading Library (libthr, -lthr) to implement IEEE Std 1003.1-2001 (“POSIX.1”) pthread(3) functionality.</p>
