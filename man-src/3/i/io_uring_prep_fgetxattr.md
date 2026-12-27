---
title: "io_uring_prep_fgetxattr(3)"
name: "io_uring_prep_fgetxattr"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_prep_fgetxattr/"
description: "io_uring_prep_getxattr, io_uring_prep_fgetxattr – prepare a request to get an extended attribute value"
---

<p>io_uring_prep_getxattr, io_uring_prep_fgetxattr – prepare a request to get an extended attribute value</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
void io_uring_prep_getxattr(struct io_uring_sqe *sqe,
                            const char *name,
                            char *value,
                            const char *path,
                            unsigned int len);
void io_uring_prep_fgetxattr(struct io_uring_sqe *sqe,
                             int fd,
                             const char *name,
                             char *value,
                             unsigned int len);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_prep_getxattr</b>(3) function prepares a request to get an extended attribute value. The submission queue entry <i>sqe</i> is setup to get the <i>value</i> of the extended attribute identified by <i>name</i> and associated with the given <i>path</i> in the filesystem. The <i>len</i> argument specifies the size (in bytes) of <i>value</i>.</p>
<p><b>io_uring_prep_fgetxattr</b>(3) is identical to <b>io_uring_prep_getxattr</b>(3), only the open file referred to by <i>fd</i> is interrogated in place of <i>path</i>.</p>
<p>This function prepares an async <b><a href="/docs/linux/man/2-getxattr/">getxattr</a></b>(2) request. See that man page for details.</p>
 <h2>RETURN VALUE</h2>
<p>None</p>
 <h2>SEE ALSO</h2>
<p><b>io_uring_get_sqe</b>(3), <b><a href="/docs/linux/man/2-getxattr/">getxattr</a></b>(2)</p>
