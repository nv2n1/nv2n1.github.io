---
title: "cap_rights_limit(2)"
name: "cap_rights_limit"
section: "2"
letter: "c"
url: "/docs/linux/man/2-cap_rights_limit/"
description: "cap_rights_limit – limit capability rights"
---

<p><code>cap_rights_limit</code> – limit capability rights</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/capsicum.h&gt;
int
cap_rights_limit(int fd, const cap_rights_t *rights);</code></pre><h2>DESCRIPTION</h2>
<p>When a file descriptor is created by a function such as <a href="/docs/linux/man/2-accept/">accept</a>(2), <a href="/docs/linux/man/2-accept4/">accept4</a>(2), fhopen(2), kqueue(2), <a href="/docs/linux/man/2-mq_open/">mq_open</a>(2), <a href="/docs/linux/man/2-open/">open</a>(2), <a href="/docs/linux/man/2-openat/">openat</a>(2), pdfork(2), <a href="/docs/linux/man/2-pipe/">pipe</a>(2), shm_open(2), <a href="/docs/linux/man/2-socket/">socket</a>(2) or <a href="/docs/linux/man/2-socketpair/">socketpair</a>(2), it is assigned all capability rights. Those rights can be reduced (but never expanded) by using the <code>cap_rights_limit</code>() system call. Once capability rights are reduced, operations on the file descriptor will be limited to those permitted by <var>rights</var>.</p>
<p>The <var>rights</var> argument should be prepared using cap_rights_init(3) family of functions.</p>
<p>Capability rights assigned to a file descriptor can be obtained with the cap_rights_get(3) function.</p>
<p>The complete list of the capability rights can be found in the rights(4) manual page.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, the value 0 is returned; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>EXAMPLES</h2>
<p>The following example demonstrates how to limit file descriptor capability rights to allow reading only.</p> <pre>cap_rights_t setrights;
char buf[1];
int fd;

fd = open(&quot;/tmp/foo&quot;, O_RDWR);
if (fd &lt; 0)
	err(1, &quot;open() failed&quot;);

if (cap_enter() &lt; 0)
	err(1, &quot;cap_enter() failed&quot;);

cap_rights_init(&amp;setrights, CAP_READ);
if (cap_rights_limit(fd, &amp;setrights) &lt; 0)
	err(1, &quot;cap_rights_limit() failed&quot;);

buf[0] = 'X';

if (write(fd, buf, sizeof(buf)) &gt; 0)
	errx(1, &quot;write() succeeded!&quot;);

if (read(fd, buf, sizeof(buf)) &lt; 0)
	err(1, &quot;read() failed&quot;);</pre> <h2>ERRORS</h2>
<p><code>cap_rights_limit</code>() succeeds unless:</p>
<dl> 
<dt>[<code>EBADF</code>]</dt> 
<dd>The <var>fd</var> argument is not a valid active descriptor.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>An invalid right has been requested in <var>rights</var>.</dd> 
<dt>[<code>ENOTCAPABLE</code>]</dt> 
<dd>The <var>rights</var> argument contains capability rights not present for the given file descriptor. Capability rights list can only be reduced, never expanded.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-accept/">accept</a>(2), <a href="/docs/linux/man/2-accept4/">accept4</a>(2), cap_enter(2), fhopen(2), kqueue(2), <a href="/docs/linux/man/2-mq_open/">mq_open</a>(2), <a href="/docs/linux/man/2-open/">open</a>(2), <a href="/docs/linux/man/2-openat/">openat</a>(2), pdfork(2), <a href="/docs/linux/man/2-pipe/">pipe</a>(2), <a href="/docs/linux/man/2-read/">read</a>(2), shm_open(2), <a href="/docs/linux/man/2-socket/">socket</a>(2), <a href="/docs/linux/man/2-socketpair/">socketpair</a>(2), <a href="/docs/linux/man/2-write/">write</a>(2), cap_rights_get(3), cap_rights_init(3), <a href="/docs/linux/man/3-err/">err</a>(3), capsicum(4), rights(4)</p> <h2>HISTORY</h2>
<p>The <code>cap_rights_limit</code>() function first appeared in FreeBSD 8.3. Support for capabilities and capabilities mode was developed as part of the TrustedBSD Project.</p> <h2>AUTHORS</h2>
<p>This function was created by Pawel Jakub Dawidek &lt;<a href="mailto:pawel@dawidek.net">pawel@dawidek.net</a>&gt; under sponsorship of the FreeBSD Foundation.</p>
