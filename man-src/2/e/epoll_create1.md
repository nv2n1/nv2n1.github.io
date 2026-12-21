---

title: "epoll_create1(2)"
name: "epoll_create1"
section: "2"
letter: "e"
url: "/docs/linux/man/2-epoll_create1/"
description: "epoll_create, epoll_create1 – open an epoll file descriptor"
---

<p>epoll_create, epoll_create1 – open an epoll file descriptor</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/epoll.h&gt;
int epoll_create(int size);
int epoll_create1(int flags);</code></pre><h2>DESCRIPTION</h2>
<p><b>epoll_create</b>() creates a new <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7) instance. Since Linux 2.6.8, the <i>size</i> argument is ignored, but must be greater than zero; see HISTORY.</p>
<p><b>epoll_create</b>() returns a file descriptor referring to the new epoll instance. This file descriptor is used for all the subsequent calls to the <b>epoll</b> interface. When no longer required, the file descriptor returned by <b>epoll_create</b>() should be closed by using <b><a href="/docs/linux/man/2-close/">close</a></b>(2). When all file descriptors referring to an epoll instance have been closed, the kernel destroys the instance and releases the associated resources for reuse.</p> <h3>epoll_create1()</h3>
<p>If <i>flags</i> is 0, then, other than the fact that the obsolete <i>size</i> argument is dropped, <b>epoll_create1</b>() is the same as <b>epoll_create</b>(). The following value can be included in <i>flags</i> to obtain different behavior:</p>
<dl> 
<dt><b>EPOLL_CLOEXEC</b></dt> 
<dd>Set the close-on-exec (<b>FD_CLOEXEC</b>) flag on the new file descriptor. See the description of the <b>O_CLOEXEC</b> flag in <b><a href="/docs/linux/man/2-open/">open</a></b>(2) for reasons why this may be useful.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, these system calls return a file descriptor (a nonnegative integer). On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>size</i> is not positive.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>(<b>epoll_create1</b>()) Invalid value specified in <i>flags</i>.</dd> 
<dt><b>EMFILE</b></dt> 
<dd>The per-process limit on the number of open file descriptors has been reached.</dd> 
<dt><b>ENFILE</b></dt> 
<dd>The system-wide limit on the total number of open files has been reached.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>There was insufficient memory to create the kernel object.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>epoll_create</b>()</dt> 
<dd>Linux 2.6, glibc 2.3.2.</dd> 
<dt><b>epoll_create1</b>()</dt> 
<dd>Linux 2.6.27, glibc 2.9.</dd>
</dl>
<p>In the initial <b>epoll_create</b>() implementation, the <i>size</i> argument informed the kernel of the number of file descriptors that the caller expected to add to the <b>epoll</b> instance. The kernel used this information as a hint for the amount of space to initially allocate in internal data structures describing events. (If necessary, the kernel would allocate more space if the caller's usage exceeded the hint given in <i>size</i>.) Nowadays, this hint is no longer required (the kernel dynamically sizes the required data structures without needing the hint), but <i>size</i> must still be greater than zero, in order to ensure backward compatibility when new <b>epoll</b> applications are run on older kernels.</p>
<p>Prior to Linux 2.6.29, a <i>/proc/sys/fs/epoll/max_user_instances</i> kernel parameter limited live epolls for each real user ID, and caused <b>epoll_create</b>() to fail with <b>EMFILE</b> on overrun.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-close/">close</a></b>(2), <b><a href="/docs/linux/man/2-epoll_ctl/">epoll_ctl</a></b>(2), <b><a href="/docs/linux/man/2-epoll_wait/">epoll_wait</a></b>(2), <b>ioctl_eventpoll</b>(2), <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7)</p>
