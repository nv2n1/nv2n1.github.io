---
title: "io_uring_prep_openat_direct(3)"
name: "io_uring_prep_openat_direct"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_prep_openat_direct/"
description: "io_uring_prep_openat – prepare an openat request"
---

<p>io_uring_prep_openat – prepare an openat request</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;sys/stat.h&gt;
#include &lt;fcntl.h&gt;
#include &lt;liburing.h&gt;
void io_uring_prep_open(struct io_uring_sqe *sqe,
                          const char *path,
                          int flags,
                          mode_t mode);
void io_uring_prep_open_direct(struct io_uring_sqe *sqe,
                                 const char *path,
                                 int flags,
                                 mode_t mode,
                                 unsigned file_index);
void io_uring_prep_openat(struct io_uring_sqe *sqe,
                          int dfd,
                          const char *path,
                          int flags,
                          mode_t mode);
void io_uring_prep_openat_direct(struct io_uring_sqe *sqe,
                                 int dfd,
                                 const char *path,
                                 int flags,
                                 mode_t mode,
                                 unsigned file_index);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_prep_openat</b>(3) function prepares an openat request. The submission queue entry <i>sqe</i> is setup to use the directory file descriptor <i>dfd</i> to start opening a file described by <i>path</i> and using the open flags in <i>flags</i> and using the file mode bits specified in <i>mode</i>. Similarly <b>io_uring_prep_open</b>(3) prepares an open request.</p>
<p>If the direct variant is used, the application must first have registered a file table using <b>io_uring_register_files</b>(3) of the appropriate size. Once registered, a direct accept request may use any entry in that table and is specified in <i>file_index</i> , as long as it is within the size of the registered table. If a specified entry already contains a file, the file will first be removed from the table and closed. It's consistent with the behavior of updating an existing file with <b>io_uring_register_files_update</b>(3).</p>
<p>If <b>IORING_FILE_INDEX_ALLOC</b> is used as the <i>file_index</i> for a direct open, then io_uring will allocate a free direct descriptor in the existing table. The allocated descriptor is returned in the CQE <i>res</i> field just like it would be for a non-direct open request. If no more entries are available in the direct descriptor table, <b>-ENFILE</b> is returned instead.</p>
<p>Direct descriptors are io_uring private file descriptors. They avoid some of the overhead associated with thread shared file tables, and can be used in any subsequent io_uring request that takes a file descriptor. To do so, <b>IOSQE_FIXED_FILE</b> must be set in the SQE <i>flags</i> member, and the SQE <i>fd</i> field should use the direct descriptor value rather than the regular file descriptor. Direct descriptors are managed like registered files.</p>
<p>The directory file descriptor <i>dfd</i> is always a regular file descriptor.</p>
<p>Note that old kernels don't check the SQE <i>file_index</i> field, which is not a problem for liburing helpers, but users of the raw io_uring interface need to zero SQEs to avoid unexpected behavior.</p>
<p>These functions prepare an async <b><a href="/docs/linux/man/2-openat/">openat</a></b>(2) or <b><a href="/docs/linux/man/2-open/">open</a></b>(2) request. See that man page for details.</p>
 <h2>RETURN VALUE</h2>
<p>None</p> <h2>ERRORS</h2>
<p>The CQE <i>res</i> field will contain the result of the operation. See the related man page for details on possible values. Note that where synchronous system calls will return <b>-1</b> on failure and set <i>errno</i> to the actual error value, io_uring never uses <i>errno</i>. Instead it returns the negated <i>errno</i> directly in the CQE <i>res</i> field.</p> <h2>NOTES</h2>
<p>As with any request that passes in data in a struct, that data must remain valid until the request has been successfully submitted. It need not remain valid until completion. Once a request has been submitted, the in-kernel state is stable. Very early kernels (5.4 and earlier) required state to be stable until the completion occurred. Applications can test for this behavior by inspecting the <b>IORING_FEAT_SUBMIT_STABLE</b> flag passed back from <b>io_uring_queue_init_params</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>io_uring_get_sqe</b>(3), <b>io_uring_submit</b>(3), <b><a href="/docs/linux/man/2-io_uring_register/">io_uring_register</a></b>(2), <b><a href="/docs/linux/man/2-openat/">openat</a></b>(2)</p>
