---

title: "getentropy(3)"
name: "getentropy"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getentropy/"
description: "getentropy – fill a buffer with random bytes"
---

<p>getentropy – fill a buffer with random bytes</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int getentropy(size_t length;
               void buffer[length], size_t length);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>getentropy():</p><pre><code>    _DEFAULT_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>getentropy</b>() function writes <i>length</i> bytes of high-quality random data to the buffer starting at the location pointed to by <i>buffer</i>. The maximum permitted value for the <i>length</i> argument is 256.</p>
<p>A successful call to <b>getentropy</b>() always provides the requested number of bytes of entropy.</p> <h2>RETURN VALUE</h2>
<p>On success, this function returns zero. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd>Part or all of the buffer specified by <i>buffer</i> and <i>length</i> is not in valid addressable memory.</dd> 
<dt><b>EIO</b></dt> 
<dd><i>length</i> is greater than 256.</dd> 
<dt><b>EIO</b></dt> 
<dd>An unspecified error occurred while trying to overwrite <i>buffer</i> with random data.</dd> 
<dt><b>ENOSYS</b></dt> 
<dd>This kernel version does not implement the <b><a href="/docs/linux/man/2-getrandom/">getrandom</a></b>(2) system call required to implement this function.</dd>
</dl> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>OpenBSD 5.6, glibc 2.25, FreeBSD 12.0, POSIX.1-2024.</p> <h2>NOTES</h2>
<p>The <b>getentropy</b>() function is implemented using <b><a href="/docs/linux/man/2-getrandom/">getrandom</a></b>(2).</p>
<p>Whereas the glibc wrapper makes <b><a href="/docs/linux/man/2-getrandom/">getrandom</a></b>(2) a cancelation point, <b>getentropy</b>() is not a cancelation point.</p>
<p><b>getentropy</b>() is also declared in <b>&lt;sys/random.h&gt;</b>. (No feature test macro need be defined to obtain the declaration from that header file.)</p>
<p>A call to <b>getentropy</b>() may block if the system has just booted and the kernel has not yet collected enough randomness to initialize the entropy pool. In this case, <b>getentropy</b>() will keep blocking even if a signal is handled, and will return only once the entropy pool has been initialized.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-getrandom/">getrandom</a></b>(2), <b><a href="/docs/linux/man/4-urandom/">urandom</a></b>(4), <b><a href="/docs/linux/man/7-random/">random</a></b>(7)</p>
