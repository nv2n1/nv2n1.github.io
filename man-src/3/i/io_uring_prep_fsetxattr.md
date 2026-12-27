---
title: "io_uring_prep_fsetxattr(3)"
name: "io_uring_prep_fsetxattr"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_prep_fsetxattr/"
description: "io_uring_prep_setxattr, io_uring_prep_fsetxattr – prepare a request to set an extended attribute value"
---

<p>io_uring_prep_setxattr, io_uring_prep_fsetxattr – prepare a request to set an extended attribute value</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
void io_uring_prep_setxattr(struct io_uring_sqe *sqe,
                            const char *name,
                            const char *value,
                            const char *path,
                            int flags,
                            unsigned int len);
void io_uring_prep_fsetxattr(struct io_uring_sqe *sqe,
                             int fd,
                             const char *name,
                             const char *value,
                             int flags,
                             unsigned int len);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_prep_setxattr</b>(3) function prepares a request to set an extended attribute value. The submission queue entry <i>sqe</i> is setup to set the <i>value</i> of the extended attribute identified by <i>name</i> and associated with the given <i>path</i> in the filesystem with modifier flags <i>flags</i>. The <i>len</i> argument specifies the size (in bytes) of <i>value</i>.</p>
<p><b>io_uring_prep_fsetxattr</b>(3) is identical to <b>io_uring_prep_setxattr</b>(3), only the extended attribute is set on the open file referred to by <i>fd</i> in place of <i>path</i>.</p>
<p>This function prepares an async <b><a href="/docs/linux/man/2-setxattr/">setxattr</a></b>(2) request. See that man page for details.</p>
 <h2>RETURN VALUE</h2>
<p>None</p>
 <h2>SEE ALSO</h2>
<p><b>io_uring_get_sqe</b>(3), <b><a href="/docs/linux/man/2-setxattr/">setxattr</a></b>(2)</p>
