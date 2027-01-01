---
title: "filemon(4)"
name: "filemon"
section: "4"
letter: "f"
url: "/docs/linux/man/4-filemon/"
description: "filemon – the filemon device"
---

<p><code>filemon</code> – the filemon device</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;dev/filemon/filemon.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>filemon</code> device allows a process to collect file operations data of its children. The device /dev/filemon responds to two <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) calls.</p>
<p><code>filemon</code> is not intended to be a security auditing tool. Many system calls are not tracked and binaries of foreign ABI will not be fully audited. It is intended for auditing of processes for the purpose of determining its dependencies in an efficient and easily parsable format. An example of this is <a href="/docs/linux/man/1-make/">make</a>(1) which uses this module with <b>.MAKE.MODE=meta</b> to handle incremental builds more smartly.</p>
<p>System calls are denoted using the following single letters:</p>

<dl> 
<dt>‘<code>A</code>’</dt> 
<dd><a href="/docs/linux/man/2-openat/">openat</a>(2). The next log entry may be lacking an absolute path or be inaccurate.</dd> 
<dt>‘<code>C</code>’</dt> 
<dd><a href="/docs/linux/man/2-chdir/">chdir</a>(2)</dd> 
<dt>‘<code>D</code>’</dt> 
<dd><a href="/docs/linux/man/2-unlink/">unlink</a>(2)</dd> 
<dt>‘<code>E</code>’</dt> 
<dd>exec(2)</dd> 
<dt>‘<code>F</code>’</dt> 
<dd><a href="/docs/linux/man/2-fork/">fork</a>(2), <a href="/docs/linux/man/2-vfork/">vfork</a>(2)</dd> 
<dt>‘<code>L</code>’</dt> 
<dd><a href="/docs/linux/man/2-link/">link</a>(2), <a href="/docs/linux/man/2-linkat/">linkat</a>(2), <a href="/docs/linux/man/2-symlink/">symlink</a>(2), <a href="/docs/linux/man/2-symlinkat/">symlinkat</a>(2)</dd> 
<dt>‘<code>M</code>’</dt> 
<dd><a href="/docs/linux/man/2-rename/">rename</a>(2)</dd> 
<dt>‘<code>R</code>’</dt> 
<dd><a href="/docs/linux/man/2-open/">open</a>(2) or <a href="/docs/linux/man/2-openat/">openat</a>(2) for read</dd> 
<dt>‘<code>W</code>’</dt> 
<dd><a href="/docs/linux/man/2-open/">open</a>(2) or <a href="/docs/linux/man/2-openat/">openat</a>(2) for write</dd> 
<dt>‘<code>X</code>’</dt> 
<dd>_exit(2)</dd>
</dl>
<p>Note that ‘<code>R</code>’ following ‘<code>W</code>’ records can represent a single <a href="/docs/linux/man/2-open/">open</a>(2) for R/W, or two separate <a href="/docs/linux/man/2-open/">open</a>(2) calls, one for ‘<code>R</code>’ and one for ‘<code>W</code>’. Note that only successful system calls are captured.</p> <h2>IOCTLS</h2>
<p>User mode programs communicate with the <code>filemon</code> driver through a number of ioctls which are described below. Each takes a single argument.</p>
<dl> 
<dt><code>FILEMON_SET_FD</code></dt> 
<dd>Write the internal tracing buffer to the supplied open file descriptor.</dd> 
<dt><code>FILEMON_SET_PID</code></dt> 
<dd>Child process ID to trace. This should normally be done under the control of a parent in the child after <a href="/docs/linux/man/2-fork/">fork</a>(2) but before anything else. See the example below.</dd>
</dl> <h2>RETURN VALUES</h2>
<p>The <code>ioctl</code>() function returns the value 0 if successful; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>ioctl</code>() system call with <code>FILEMON_SET_FD</code> will fail if:</p>
<dl> 
<dt>[<code>EEXIST</code>]</dt> 
<dd>The <code>filemon</code> handle is already associated with a file descriptor.</dd>
</dl>
<p>The <code>ioctl</code>() system call with <code>FILEMON_SET_PID</code> will fail if:</p>
<dl> 
<dt>[<code>ESRCH</code>]</dt> 
<dd>No process having the specified process ID exists.</dd> 
<dt>[<code>EBUSY</code>]</dt> 
<dd>The process ID specified is already being traced and was not the current process.</dd>
</dl>
<p>The <code>close</code>() system call on the filemon file descriptor may fail with the errors from <a href="/docs/linux/man/2-write/">write</a>(2) if any error is encountered while writing the log. It may also fail if:</p>
<dl> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>An invalid address was used for a traced system call argument, resulting in no log entry for the system call.</dd> 
<dt>[<code>ENAMETOOLONG</code>]</dt> 
<dd>An argument for a traced system call was too long, resulting in no log entry for the system call.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/dev/filemon</dt> <dd style="width: auto;"> </dd>
</dl> <h2>EXAMPLES</h2> <pre>#include &lt;sys/types.h&gt;
#include &lt;sys/stat.h&gt;
#include &lt;sys/wait.h&gt;
#include &lt;sys/ioctl.h&gt;
#include &lt;dev/filemon/filemon.h&gt;
#include &lt;fcntl.h&gt;
#include &lt;err.h&gt;
#include &lt;unistd.h&gt;

static void
open_filemon(void)
{
	pid_t child;
	int fm_fd, fm_log;

	if ((fm_fd = open(&quot;/dev/filemon&quot;, O_RDWR | O_CLOEXEC)) == -1)
		err(1, &quot;open(\&quot;/dev/filemon\&quot;, O_RDWR)&quot;);
	if ((fm_log = open(&quot;filemon.out&quot;,
	    O_CREAT | O_WRONLY | O_TRUNC | O_CLOEXEC, DEFFILEMODE)) == -1)
		err(1, &quot;open(filemon.out)&quot;);

	if (ioctl(fm_fd, FILEMON_SET_FD, &amp;fm_log) == -1)
		err(1, &quot;Cannot set filemon log file descriptor&quot;);

	if ((child = fork()) == 0) {
		child = getpid();
		if (ioctl(fm_fd, FILEMON_SET_PID, &amp;child) == -1)
			err(1, &quot;Cannot set filemon PID&quot;);
		/* Do something here. */
	} else {
		wait(&amp;child);
		close(fm_fd);
	}
}</pre> <p>Creates a file named filemon.out and configures the <code>filemon</code> device to write the <code>filemon</code> buffer contents to it.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-dtrace/">dtrace</a>(1), ktrace(1), <a href="/docs/linux/man/1-script/">script</a>(1), truss(1), <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2)</p> <h2>HISTORY</h2>
<p>A <code>filemon</code> device appeared in FreeBSD 9.1.</p> <h2>BUGS</h2>
<p>Unloading the module may panic the system, thus requires using <code>kldunload -f</code>.</p>
