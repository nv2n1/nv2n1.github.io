---

title: "flopen(3)"
name: "flopen"
section: "3"
letter: "f"
url: "/docs/linux/man/3-flopen/"
description: "flopen, flopenat – Reliably open and lock a file"
---

<p><code>flopen</code>, <code>flopenat</code> – Reliably open and lock a file</p> <h2>LIBRARY</h2>
<p>library “libbsd”</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;sys/fcntl.h&gt;
  
  #include &lt;libutil.h&gt; (See
    libbsd(7) for include usage.)
  
  int
  
  flopen(const
    char *path, int
    flags);
int
  
  flopen(const
    char *path, int
    flags, mode_t
    mode);
int
  
  flopenat(int
    fd, const char
    *path, int
  flags);
int
  
  flopenat(int
    fd, const char
    *path, int flags,
    mode_t mode);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>flopen</code>() function opens or creates a file and acquires an exclusive lock on it. It is essentially equivalent with calling <code>open</code>() with the same parameters followed by <code>flock</code>() with an <var>operation</var> argument of <code>LOCK_EX</code>, except that <code>flopen</code>() will attempt to detect and handle races that may occur between opening / creating the file and locking it. Thus, it is well suited for opening lock files, PID files, spool files, mailboxes and other kinds of files which are used for synchronization between processes.</p>
<p>If <var>flags</var> includes <code>O_NONBLOCK</code> and the file is already locked, <code>flopen</code>() will fail and set <var>errno</var> to <code>EWOULDBLOCK</code>.</p>
<p>As with <code>open</code>(), the additional <var>mode</var> argument is required if <var>flags</var> includes <code>O_CREAT</code>.</p>
<p>The <code>flopenat</code>() function is equivalent to the <code>flopen</code>() function except in the case where the <var>path</var> specifies a relative path. In this case the file to be opened is determined relative to the directory associated with the file descriptor <var>fd</var> instead of the current working directory. If <code>flopenat</code>() is passed the special value <code>AT_FDCWD</code> in the <var>fd</var> parameter, the current working directory is used and the behavior is identical to a call to <code>flopen</code>().</p> <h2>RETURN VALUES</h2>
<p>If successful, <code>flopen</code>() returns a valid file descriptor. Otherwise, it returns -1, and sets <var>errno</var> as described in <a href="/docs/linux/man/2-flock/">flock</a>(2) and <a href="/docs/linux/man/2-open/">open</a>(2).</p> <h2>SEE ALSO</h2>
<p>errno(2), <a href="/docs/linux/man/2-flock/">flock</a>(2), <a href="/docs/linux/man/2-open/">open</a>(2)</p> <h2>AUTHORS</h2>
<p>The <code>flopen</code> function and this manual page were written by Dag-Erling Smørgrav &lt;<a href="mailto:des@FreeBSD.org">des@FreeBSD.org</a>&gt;.</p>
