---
title: "io_uring_prep_pipe_direct(3)"
name: "io_uring_prep_pipe_direct"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_prep_pipe_direct/"
description: "io_uring_prep_pipe – prepare a pipe creation request"
---

<p>io_uring_prep_pipe – prepare a pipe creation request</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
void io_uring_prep_pipe(struct io_uring_sqe *sqe,
                        int *fds,
                        int pipe_flags);
void io_uring_prep_pipe_direct(struct io_uring_sqe *sqe,
                               int *fds,
                               int pipe_flags,
                               unsigned int file_index);
</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_prep_pipe</b>(3) function prepares a pipe creation request. The submission queue entry <i>sqe</i> is setup to create a pipe with the created descriptors being copied to the array indicated by <i>fds</i> and using <i>pipe_flags</i> as the pipe creation flags. See <b><a href="/docs/linux/man/2-pipe2/">pipe2</a>(2)</b> for details on the flags accepted.</p>
<p>The <b>io_uring_prep_pipe_direct</b>(3) function works in the same way, however it uses fixed/registered file descriptors rather than normal file descriptors. This helper takes an additional <i>file_index</i> argument, which can set to either an explicit direct descriptor offset to create the two pipe file descriptors at, or it can be set to <b>IORING_FILE_INDEX_ALLOC</b> to let io_uring pick any available descriptors for the read and write side of the pipe. If a specific index is given, the read side of the pipe will be created at that offset, if free, and the write side will be created at the next (+1) index. Both of these must be currently unused, or the operation will fail. Also see <b>io_uring_prep_accept_direct</b>(3) or <b>io_uring_prep_socket_direct</b>(3) for details on the <i>file_index</i> parameter.</p>
<p>For both the direct and normal file descriptor pipe request, the resulting input/read side of the pipe will be stored in <i>fds[0]</i> and the output/write side of the pipe will be stored in <i>fds[1]</i> upon successful completion of this request.</p>
<p>This function prepares an async <b><a href="/docs/linux/man/2-pipe2/">pipe2</a></b>(2) request. See that man page for details.</p>
 <h2>RETURN VALUE</h2>
<p>None</p> <h2>ERRORS</h2>
<p>The CQE <i>res</i> field will contain the result of the operation. See the related man page for details on possible values. Note that where synchronous system calls will return <b>-1</b> on failure and set <i>errno</i> to the actual error value, io_uring never uses <i>errno</i>. Instead it returns the negated <i>errno</i> directly in the CQE <i>res</i> field.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_get_sqe</b>(3), <b>io_uring_submit</b>(3), <b><a href="/docs/linux/man/2-pipe2/">pipe2</a></b>(2), <b>io_uring_prep_accept_direct</b>(3), <b>io_uring_prep_socket_direct</b>(3)</p>
