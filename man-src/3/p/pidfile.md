---
title: "pidfile(3)"
name: "pidfile"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pidfile/"
description: "pidfile_open, pidfile_write, pidfile_close, pidfile_remove, pidfile_fileno – library for PID files handling"
---

<p><code>pidfile_open</code>, <code>pidfile_write</code>, <code>pidfile_close</code>, <code>pidfile_remove</code>, <code>pidfile_fileno</code> – library for PID files handling</p> <h2>LIBRARY</h2>
<p>library “libbsd”</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;libutil.h&gt; (See libbsd(7)
    for include usage.)
  
  struct pidfh *
  
  pidfile_open(const
    char *path, mode_t
    mode, pid_t
    *pidptr);
int
  
  pidfile_write(struct
    pidfh *pfh);
int
  
  pidfile_close(struct
    pidfh *pfh);
int
  
  pidfile_remove(struct
    pidfh *pfh);
int
  
  pidfile_fileno(struct
    pidfh *pfh);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>pidfile</code> family of functions allows daemons to handle PID files. It uses <a href="/docs/linux/man/3-flopen/">flopen</a>(3bsd) to lock a pidfile and detect already running daemons.</p>
<p>The <code>pidfile_open</code>() function opens (or creates) a file specified by the <var>path</var> argument and locks it. If <var>pidptr</var> argument is not <code>NULL</code> and file can not be locked, the function will use it to store a PID of an already running daemon or <code>-1</code> in case daemon did not write its PID yet. The function does not write process' PID into the file here, so it can be used before <code>fork</code>()ing and exit with a proper error message when needed. If the <var>path</var> argument is <code>NULL</code>, /var/run/⟨<var>progname</var>⟩.pid file will be used. The <code>pidfile_open</code>() function sets the O_CLOEXEC close-on-exec flag when opening the pidfile.</p>
<p>The <code>pidfile_write</code>() function writes process' PID into a previously opened file. The file is truncated before write, so calling the <code>pidfile_write</code>() function multiple times is supported.</p>
<p>The <code>pidfile_close</code>() function closes a pidfile. It should be used after daemon <code>fork</code>()s to start a child process.</p>
<p>The <code>pidfile_remove</code>() function closes and removes a pidfile.</p>
<p>The <code>pidfile_fileno</code>() function returns the file descriptor for the open pidfile.</p> <h2>RETURN VALUES</h2>
<p>The <code>pidfile_open</code>() function returns a valid pointer to a <var>pidfh</var> structure on success, or <code>NULL</code> if an error occurs. If an error occurs, <var>errno</var> will be set.</p>
<p> <br/> The <code>pidfile_write</code>(), <code>pidfile_close</code>(), and <code>pidfile_remove</code>() functions return the value 0 if successful; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p>
<p>The <code>pidfile_fileno</code>() function returns the low-level file descriptor. It returns <code>-1</code> and sets <var>errno</var> if a NULL <var>pidfh</var> is specified, or if the pidfile is no longer open.</p> <h2>EXAMPLES</h2>
<p>The following example shows in which order these functions should be used. Note that it is safe to pass <code>NULL</code> to <code>pidfile_write</code>(), <code>pidfile_remove</code>(), <code>pidfile_close</code>() and <code>pidfile_fileno</code>() functions.</p> <pre>struct pidfh *pfh;
pid_t otherpid, childpid;

pfh = pidfile_open(&quot;/var/run/daemon.pid&quot;, 0600, &amp;otherpid);
if (pfh == NULL) {
	if (errno == EEXIST) {
		errx(EXIT_FAILURE, &quot;Daemon already running, pid: %jd.&quot;,
		    (intmax_t)otherpid);
	}
	/* If we cannot create pidfile from other reasons, only warn. */
	warn(&quot;Cannot open or create pidfile&quot;);
	/*
	 * Even though pfh is NULL we can continue, as the other pidfile_*
	 * function can handle such situation by doing nothing except setting
	 * errno to EINVAL.
	 */
}

if (daemon(0, 0) == -1) {
	warn(&quot;Cannot daemonize&quot;);
	pidfile_remove(pfh);
	exit(EXIT_FAILURE);
}

pidfile_write(pfh);

for (;;) {
	/* Do work. */
	childpid = fork();
	switch (childpid) {
	case -1:
		syslog(LOG_ERR, &quot;Cannot fork(): %s.&quot;, strerror(errno));
		break;
	case 0:
		pidfile_close(pfh);
		/* Do child work. */
		break;
	default:
		syslog(LOG_INFO, &quot;Child %jd started.&quot;, (intmax_t)childpid);
		break;
	}
}

pidfile_remove(pfh);
exit(EXIT_SUCCESS);</pre> <h2>ERRORS</h2>
<p>The <code>pidfile_open</code>() function will fail if:</p>
<dl> 
<dt>[<code>EEXIST</code>]</dt> 
<dd>Some process already holds the lock on the given pidfile, meaning that a daemon is already running. If <var>pidptr</var> argument is not <code>NULL</code> the function will use it to store a PID of an already running daemon or <code>-1</code> in case daemon did not write its PID yet.</dd> 
<dt>[<code>ENAMETOOLONG</code>]</dt> 
<dd>Specified pidfile's name is too long.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>Some process already holds the lock on the given pidfile, but PID read from there is invalid.</dd>
</dl>
<p>The <code>pidfile_open</code>() function may also fail and set <var>errno</var> for any errors specified for the <a href="/docs/linux/man/2-fstat/">fstat</a>(2), <a href="/docs/linux/man/2-open/">open</a>(2), and <a href="/docs/linux/man/2-read/">read</a>(2) calls.</p>
<p>The <code>pidfile_write</code>() function will fail if:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>Improper function use. Probably called before <code>pidfile_open</code>().</dd>
</dl>
<p>The <code>pidfile_write</code>() function may also fail and set <var>errno</var> for any errors specified for the <a href="/docs/linux/man/2-fstat/">fstat</a>(2), <a href="/docs/linux/man/2-ftruncate/">ftruncate</a>(2), and <a href="/docs/linux/man/2-write/">write</a>(2) calls.</p>
<p>The <code>pidfile_close</code>() function may fail and set <var>errno</var> for any errors specified for the <a href="/docs/linux/man/2-close/">close</a>(2) and <a href="/docs/linux/man/2-fstat/">fstat</a>(2) calls.</p>
<p>The <code>pidfile_remove</code>() function will fail if:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>Improper function use. Probably called not from the process which made <code>pidfile_write</code>().</dd>
</dl>
<p>The <code>pidfile_remove</code>() function may also fail and set <var>errno</var> for any errors specified for the <a href="/docs/linux/man/2-close/">close</a>(2), <a href="/docs/linux/man/2-fstat/">fstat</a>(2), <a href="/docs/linux/man/2-write/">write</a>(2), and <a href="/docs/linux/man/2-unlink/">unlink</a>(2) system calls and the <a href="/docs/linux/man/3-flopen/">flopen</a>(3bsd) library function.</p>
<p>The <code>pidfile_fileno</code>() function will fail if:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>Improper function use. Probably called not from the process which used <code>pidfile_open</code>().</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-open/">open</a>(2), <a href="/docs/linux/man/3-daemon/">daemon</a>(3), <a href="/docs/linux/man/3-flopen/">flopen</a>(3bsd)</p> <h2>HISTORY</h2>
<p>The functions <code>pidfile_open</code>(), <code>pidfile_write</code>(), <code>pidfile_close</code>() and <code>pidfile_remove</code>() first appeared in FreeBSD 5.5.</p>
<p>The function <code>pidfile_fileno</code>() first appeared in FreeBSD 10.0.</p> <h2>AUTHORS</h2>
<p>The <code>pidfile</code> functionality is based on ideas from John-Mark Gurney &lt;<a href="mailto:jmg@FreeBSD.org">jmg@FreeBSD.org</a>&gt;.</p>
<p>The code and manual page was written by Pawel Jakub Dawidek &lt;<a href="mailto:pjd@FreeBSD.org">pjd@FreeBSD.org</a>&gt;.</p>
