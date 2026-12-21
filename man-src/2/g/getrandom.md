---

title: "getrandom(2)"
name: "getrandom"
section: "2"
letter: "g"
url: "/docs/linux/man/2-getrandom/"
description: "getrandom – obtain a series of random bytes"
---

<p>getrandom – obtain a series of random bytes</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/random.h&gt;
ssize_t getrandom(size_t size;
                  void buf[size], size_t size, unsigned int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>getrandom</b>() system call fills the buffer pointed to by <i>buf</i> with up to <i>size</i> random bytes. These bytes can be used to seed user-space random number generators or for cryptographic purposes.</p>
<p>By default, <b>getrandom</b>() draws entropy from the <i>urandom</i> source (i.e., the same source as the <i>/dev/urandom</i> device). This behavior can be changed via the <i>flags</i> argument.</p>
<p>If the <i>urandom</i> source has been initialized, reads of up to 256 bytes will always return as many bytes as requested and will not be interrupted by signals. No such guarantees apply for larger buffer sizes. For example, if the call is interrupted by a signal handler, it may return a partially filled buffer, or fail with the error <b>EINTR</b>.</p>
<p>If the <i>urandom</i> source has not yet been initialized, then <b>getrandom</b>() will block, unless <b>GRND_NONBLOCK</b> is specified in <i>flags</i>.</p>
<p>The <i>flags</i> argument is a bit mask that can contain zero or more of the following values ORed together:</p>
<dl> 
<dt><b>GRND_RANDOM</b></dt> 
<dd>If this bit is set, then random bytes are drawn from the <i>random</i> source (i.e., the same source as the <i>/dev/random</i> device) instead of the <i>urandom</i> source. The <i>random</i> source is limited based on the entropy that can be obtained from environmental noise. If the number of available bytes in the <i>random</i> source is less than requested in <i>size</i>, the call returns just the available random bytes. If no random bytes are available, the behavior depends on the presence of <b>GRND_NONBLOCK</b> in the <i>flags</i> argument.</dd> 
<dt><b>GRND_NONBLOCK</b></dt> 
<dd>By default, when reading from the <i>random</i> source, <b>getrandom</b>() blocks if no random bytes are available, and when reading from the <i>urandom</i> source, it blocks if the entropy pool has not yet been initialized. If the <b>GRND_NONBLOCK</b> flag is set, then <b>getrandom</b>() does not block in these cases, but instead immediately returns -1 with <i>errno</i> set to <b>EAGAIN</b>.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, <b>getrandom</b>() returns the number of bytes that were copied to the buffer <i>buf</i>. This may be less than the number of bytes requested via <i>size</i> if either <b>GRND_RANDOM</b> was specified in <i>flags</i> and insufficient entropy was present in the <i>random</i> source or the system call was interrupted by a signal.</p>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>The requested entropy was not available, and <b>getrandom</b>() would have blocked if the <b>GRND_NONBLOCK</b> flag was not set.</dd> 
<dt><b>EFAULT</b></dt> 
<dd>The address referred to by <i>buf</i> is outside the accessible address space.</dd> 
<dt><b>EINTR</b></dt> 
<dd>The call was interrupted by a signal handler; see the description of how interrupted <b><a href="/docs/linux/man/2-read/">read</a></b>(2) calls on &quot;slow&quot; devices are handled with and without the <b>SA_RESTART</b> flag in the <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7) man page.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>An invalid flag was specified in <i>flags</i>.</dd> 
<dt><b>ENOSYS</b></dt> 
<dd>The glibc wrapper function for <b>getrandom</b>() determined that the underlying kernel does not implement this system call.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 3.17, glibc 2.25.</p> <h2>NOTES</h2>
<p>For an overview and comparison of the various interfaces that can be used to obtain randomness, see <b><a href="/docs/linux/man/7-random/">random</a></b>(7).</p>
<p>Unlike <i>/dev/random</i> and <i>/dev/urandom</i>, <b>getrandom</b>() does not involve the use of pathnames or file descriptors. Thus, <b>getrandom</b>() can be useful in cases where <b><a href="/docs/linux/man/2-chroot/">chroot</a></b>(2) makes <i>/dev</i> pathnames invisible, and where an application (e.g., a daemon during start-up) closes a file descriptor for one of these files that was opened by a library.</p> <h3>Maximum number of bytes returned</h3>
<p>As of Linux 3.19 the following limits apply:</p>
<dl> 
<dt>•</dt> 
<dd>When reading from the <i>urandom</i> source, a maximum of 32Mi-1 bytes is returned by a single call to <b>getrandom</b>() on systems where <i>int</i> has a size of 32 bits.</dd> 
<dt>•</dt> 
<dd>When reading from the <i>random</i> source, a maximum of 512 bytes is returned.</dd>
</dl> <h3>Interruption by a signal handler</h3>
<p>When reading from the <i>urandom</i> source (<b>GRND_RANDOM</b> is not set), <b>getrandom</b>() will block until the entropy pool has been initialized (unless the <b>GRND_NONBLOCK</b> flag was specified). If a request is made to read a large number of bytes (more than 256), <b>getrandom</b>() will block until those bytes have been generated and transferred from kernel memory to <i>buf</i>. When reading from the <i>random</i> source (<b>GRND_RANDOM</b> is set), <b>getrandom</b>() will block until some random bytes become available (unless the <b>GRND_NONBLOCK</b> flag was specified).</p>
<p>The behavior when a call to <b>getrandom</b>() that is blocked while reading from the <i>urandom</i> source is interrupted by a signal handler depends on the initialization state of the entropy buffer and on the request size, <i>size</i>. If the entropy is not yet initialized, then the call fails with the <b>EINTR</b> error. If the entropy pool has been initialized and the request size is large (<i>size</i> &gt; 256), the call either succeeds, returning a partially filled buffer, or fails with the error <b>EINTR</b>. If the entropy pool has been initialized and the request size is small (<i>size</i> &lt;= 256), then <b>getrandom</b>() will not fail with <b>EINTR</b>. Instead, it will return all of the bytes that have been requested.</p>
<p>When reading from the <i>random</i> source, blocking requests of any size can be interrupted by a signal handler (the call fails with the error <b>EINTR</b>).</p>
<p>Using <b>getrandom</b>() to read small buffers (&lt;= 256 bytes) from the <i>urandom</i> source is the preferred mode of usage.</p>
<p>The special treatment of small values of <i>size</i> was designed for compatibility with OpenBSD's <b><a href="/docs/linux/man/3-getentropy/">getentropy</a></b>(3), which is nowadays supported by glibc.</p>
<p>The user of <b>getrandom</b>() <i>must</i> always check the return value, to determine whether either an error occurred or fewer bytes than requested were returned. In the case where <b>GRND_RANDOM</b> is not specified and <i>size</i> is less than or equal to 256, a return of fewer bytes than requested should never happen, but the careful programmer will check for this anyway!</p> <h2>BUGS</h2>
<p>As of Linux 3.19, the following bug exists:</p>
<dl> 
<dt>•</dt> 
<dd>Depending on CPU load, <b>getrandom</b>() does not react to interrupts before reading all bytes requested.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-getentropy/">getentropy</a></b>(3), <b><a href="/docs/linux/man/4-random/">random</a></b>(4), <b><a href="/docs/linux/man/4-urandom/">urandom</a></b>(4), <b><a href="/docs/linux/man/7-random/">random</a></b>(7), <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)</p>
