---

title: "ioctl_userfaultfd(2)"
name: "ioctl_userfaultfd"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ioctl_userfaultfd/"
description: "ioctl_userfaultfd – create a file descriptor for handling page faults in user space"
---

<p>ioctl_userfaultfd – create a file descriptor for handling page faults in user space</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/userfaultfd.h&gt;  /* Definition of UFFD* constants */
#include &lt;sys/ioctl.h&gt;
int ioctl(int fd, int op, ...);</code></pre><h2>DESCRIPTION</h2>
<p>Various <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) operations can be performed on a userfaultfd object (created by a call to <b><a href="/docs/linux/man/2-userfaultfd/">userfaultfd</a></b>(2)) using calls of the form:</p>

<pre>ioctl(fd, op, argp);
</pre><p>In the above, <i>fd</i> is a file descriptor referring to a userfaultfd object, <i>op</i> is one of the operations listed below, and <i>argp</i> is a pointer to a data structure that is specific to <i>op</i>.</p>
<p>The various <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) operations are described below. The <b>UFFDIO_API</b>, <b>UFFDIO_REGISTER</b>, and <b>UFFDIO_UNREGISTER</b> operations are used to <i>configure</i> userfaultfd behavior. These operations allow the caller to choose what features will be enabled and what kinds of events will be delivered to the application. The remaining operations are <i>range</i> operations. These operations enable the calling application to resolve page-fault events.</p>
<dl> 
<dt><b>UFFDIO_API</b>(2const)</dt> 
 
<dt><b>UFFDIO_REGISTER</b>(2const)</dt> 
 
<dt><b>UFFDIO_UNREGISTER</b>(2const)</dt> 
 
<dt><b>UFFDIO_COPY</b>(2const)</dt> 
 
<dt><b>UFFDIO_MOVE</b>(2const)</dt> 
 
<dt><b>UFFDIO_ZEROPAGE</b>(2const)</dt> 
 
<dt><b>UFFDIO_WAKE</b>(2const)</dt> 
 
<dt><b>UFFDIO_WRITEPROTECT</b>(2const)</dt> 
 
<dt><b>UFFDIO_RWPROTECT</b>(2const)</dt> 
 
<dt><b>UFFDIO_CONTINUE</b>(2const)</dt> 
 
<dt><b>UFFDIO_POISON</b>(2const)</dt> 
 
<dt><b>UFFDIO_SET_MODE</b>(2const)</dt> 

</dl> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The following general errors can occur for all of the operations described above:</p>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd><i>argp</i> does not point to a valid memory address.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>(For all operations except <b>UFFDIO_API</b>.) The userfaultfd object has not yet been enabled (via the <b>UFFDIO_API</b> operation).</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>EXAMPLES</h2>
<p>See <b><a href="/docs/linux/man/2-userfaultfd/">userfaultfd</a></b>(2).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), <b><a href="/docs/linux/man/2-userfaultfd/">userfaultfd</a></b>(2)</p>
<p><i>linux.git/Documentation/admin-guide/mm/userfaultfd.rst</i></p>
