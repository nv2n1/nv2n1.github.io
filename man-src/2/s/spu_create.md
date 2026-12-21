---

title: "spu_create(2)"
name: "spu_create"
section: "2"
letter: "s"
url: "/docs/linux/man/2-spu_create/"
description: "spu_create – create a new spu context"
---

<p>spu_create – create a new spu context</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/spu.h&gt;          /* Definition of SPU_* constants */
#include &lt;sys/syscall.h&gt;      /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
int syscall(SYS_spu_create, const char *path, unsigned int flags,
            mode_t mode, int neighbor_fd);</code></pre><p>Note: glibc provides no wrapper for spu_create(), necessitating the use of <a href="/docs/linux/man/2-syscall/">syscall</a>(2).</p><h2>DESCRIPTION</h2>
<p>The <b>spu_create</b>() system call is used on PowerPC machines that implement the Cell Broadband Engine Architecture in order to access Synergistic Processor Units (SPUs). It creates a new logical context for an SPU in <i>path</i> and returns a file descriptor associated with it. <i>path</i> must refer to a nonexistent directory in the mount point of the SPU filesystem (<b>spufs</b>). If <b>spu_create</b>() is successful, a directory is created at <i>path</i> and it is populated with the files described in <b><a href="/docs/linux/man/7-spufs/">spufs</a></b>(7).</p>
<p>When a context is created, the returned file descriptor can only be passed to <b><a href="/docs/linux/man/2-spu_run/">spu_run</a></b>(2), used as the <i>dirfd</i> argument to the <b>*at</b> family of system calls (e.g., <b><a href="/docs/linux/man/2-openat/">openat</a></b>(2)), or closed; other operations are not defined. A logical SPU context is destroyed (along with all files created within the context's <i>path</i> directory) once the last reference to the context has gone; this usually occurs when the file descriptor returned by <b>spu_create</b>() is closed.</p>
<p>The <i>mode</i> argument (minus any bits set in the process's <b><a href="/docs/linux/man/2-umask/">umask</a></b>(2)) specifies the permissions used for creating the new directory in <b>spufs</b>. See <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) for a full list of the possible <i>mode</i> values.</p>
<p>The <i>neighbor_fd</i> is used only when the <b>SPU_CREATE_AFFINITY_SPU</b> flag is specified; see below.</p>
<p>The <i>flags</i> argument can be zero or any bitwise OR-ed combination of the following constants:</p>
<dl> 
<dt><b>SPU_CREATE_EVENTS_ENABLED</b></dt> 
<dd>Rather than using signals for reporting DMA errors, use the <i>event</i> argument to <b><a href="/docs/linux/man/2-spu_run/">spu_run</a></b>(2).</dd> 
<dt><b>SPU_CREATE_GANG</b></dt> 
<dd>Create an SPU gang instead of a context. (A gang is a group of SPU contexts that are functionally related to each other and which share common scheduling parameters—priority and policy. In the future, gang scheduling may be implemented causing the group to be switched in and out as a single unit.)</dd>
<dd>A new directory will be created at the location specified by the <i>path</i> argument. This gang may be used to hold other SPU contexts, by providing a pathname that is within the gang directory to further calls to <b>spu_create</b>().</dd></dl>
<dl> 
<dt><b>SPU_CREATE_NOSCHED</b></dt> 
<dd>Create a context that is not affected by the SPU scheduler. Once the context is run, it will not be scheduled out until it is destroyed by the creating process.</dd>
<dd>Because the context cannot be removed from the SPU, some functionality is disabled for <b>SPU_CREATE_NOSCHED</b> contexts. Only a subset of the files will be available in this context directory in <b>spufs</b>. Additionally, <b>SPU_CREATE_NOSCHED</b> contexts cannot dump a core file when crashing.</dd> 
 
<dd>Creating <b>SPU_CREATE_NOSCHED</b> contexts requires the <b>CAP_SYS_NICE</b> capability.</dd></dl>
<dl> 
<dt><b>SPU_CREATE_ISOLATE</b></dt> 
<dd>Create an isolated SPU context. Isolated contexts are protected from some PPE (PowerPC Processing Element) operations, such as access to the SPU local store and the NPC register.</dd>
<dd>Creating <b>SPU_CREATE_ISOLATE</b> contexts also requires the <b>SPU_CREATE_NOSCHED</b> flag.</dd></dl>
<dl> 
<dt><b>SPU_CREATE_AFFINITY_SPU</b> (since Linux 2.6.23)</dt> 
<dd>Create a context with affinity to another SPU context. This affinity information is used within the SPU scheduling algorithm. Using this flag requires that a file descriptor referring to the other SPU context be passed in the <i>neighbor_fd</i> argument.</dd> 
<dt><b>SPU_CREATE_AFFINITY_MEM</b> (since Linux 2.6.23)</dt> 
<dd>Create a context with affinity to system memory. This affinity information is used within the SPU scheduling algorithm.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, <b>spu_create</b>() returns a new file descriptor. On failure, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>The current user does not have write access to the <b><a href="/docs/linux/man/7-spufs/">spufs</a></b>(7) mount point.</dd> 
<dt><b>EEXIST</b></dt> 
<dd>An SPU context already exists at the given pathname.</dd> 
<dt><b>EFAULT</b></dt> 
<dd><i>path</i> is not a valid string pointer in the calling process's address space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>path</i> is not a directory in the <b><a href="/docs/linux/man/7-spufs/">spufs</a></b>(7) mount point, or invalid flags have been provided.</dd> 
<dt><b>ELOOP</b></dt> 
<dd>Too many symbolic links were found while resolving <i>path</i>.</dd> 
<dt><b>EMFILE</b></dt> 
<dd>The per-process limit on the number of open file descriptors has been reached.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd><i>path</i> is too long.</dd> 
<dt><b>ENFILE</b></dt> 
<dd>The system-wide limit on the total number of open files has been reached.</dd> 
<dt><b>ENODEV</b></dt> 
<dd>An isolated context was requested, but the hardware does not support SPU isolation.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>Part of <i>path</i> could not be resolved.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>The kernel could not allocate all resources required.</dd> 
<dt><b>ENOSPC</b></dt> 
<dd>There are not enough SPU resources available to create a new context or the user-specific limit for the number of SPU contexts has been reached.</dd> 
<dt><b>ENOSYS</b></dt> 
<dd>The functionality is not provided by the current system, because either the hardware does not provide SPUs or the spufs module is not loaded.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>A part of <i>path</i> is not a directory.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The <b>SPU_CREATE_NOSCHED</b> flag has been given, but the user does not have the <b>CAP_SYS_NICE</b> capability.</dd>
</dl> <h2>FILES</h2>
<p><i>path</i> must point to a location beneath the mount point of <b>spufs</b>. By convention, it gets mounted in <i>/spu</i>.</p> <h2>STANDARDS</h2>
<p>Linux on PowerPC.</p> <h2>HISTORY</h2>
<p>Linux 2.6.16.</p>
<p>Prior to the addition of the <b>SPU_CREATE_AFFINITY_SPU</b> flag in Linux 2.6.23, the <b>spu_create</b>() system call took only three arguments (i.e., there was no <i>neighbor_fd</i> argument).</p> <h2>NOTES</h2>
<p><b>spu_create</b>() is meant to be used from libraries that implement a more abstract interface to SPUs, not to be used from regular applications. See <a href="http://www.bsc.es/projects/deepcomputing/linuxoncell/">http://www.bsc.es/projects/deepcomputing/linuxoncell/</a> for the recommended libraries.</p> <h2>EXAMPLES</h2>
<p>See <b><a href="/docs/linux/man/2-spu_run/">spu_run</a></b>(2) for an example of the use of <b>spu_create</b>()</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-close/">close</a></b>(2), <b><a href="/docs/linux/man/2-spu_run/">spu_run</a></b>(2), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7), <b><a href="/docs/linux/man/7-spufs/">spufs</a></b>(7)</p>
