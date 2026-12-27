---
title: "io_uring_prep_fixed_fd_install(3)"
name: "io_uring_prep_fixed_fd_install"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_prep_fixed_fd_install/"
description: "io_uring_prep_fixed_fd_install – prepare fixed file fd installation request"
---

<p>io_uring_prep_fixed_fd_install – prepare fixed file fd installation request</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
void io_uring_prep_fixed_fd_install(struct io_uring_sqe *sqe,
                                    int fd,
                                    unsigned int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_prep_fixed_fd_install</b>(3) helper prepares a fixed file descriptor installation. The submission queue entry <i>sqe</i> is setup to install the direct/fixed file descriptor <i>fd</i> with the specified <i>flags</i> file installation flags.</p>
<p>One use case of direct/fixed file descriptors is to turn a regular file descriptor into a direct one, reducing the overhead of any request that needs to access this file. This helper provides a way to go the other way, turning a direct descriptor into a regular file descriptor that can then subsequently be used by regular system calls that take a normal file descriptor. This can be handy if no regular file descriptor exists for this direct descriptor. Either because it was instantiated directly as a fixed descriptor, or because the regular file was closed with <b><a href="/docs/linux/man/2-close/">close</a></b>(2) after being turned into a direct descriptor.</p>
<p>Upon successful return of this request, both a normal and fixed file descriptor exists for the same file. Either one of them may be used to access the file. Either one of them may be closed without affecting the other one.</p>
<p><i>flags</i> may be either zero, or set to <b>IORING_FIXED_FD_NO_CLOEXEC</b> to indicate that the new regular file descriptor should not be closed during exec. By default, <b>O_CLOEXEC</b> will be set on the new descriptor otherwise. Setting this field to anything but those two values will result in the request being failed with <b>-EINVAL</b> in the CQE <i>res</i> field.</p>
 <h2>RETURN VALUE</h2>
<p>None</p> <h2>ERRORS</h2>
<p>The CQE <i>res</i> field will contain the result of the operation, which in this case will be the value of the new regular file descriptor. In case of failure, a negative value is returned.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_get_sqe</b>(3), <b>io_uring_submit</b>(3), <b>io_uring_register_files</b>(3), <b>io_uring_unregister_files</b>(3), <b>io_uring_prep_close_direct</b>(3), <b>io_uring_prep_openat_direct</b>(3)</p>
