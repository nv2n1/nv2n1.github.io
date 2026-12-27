---
title: "io_uring_prep_socket_direct_alloc(3)"
name: "io_uring_prep_socket_direct_alloc"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_prep_socket_direct_alloc/"
description: "io_uring_prep_socket – prepare a socket creation request"
---

<p>io_uring_prep_socket – prepare a socket creation request</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/socket.h&gt;
#include &lt;liburing.h&gt;
void io_uring_prep_socket(struct io_uring_sqe *sqe,
                          int domain,
                          int type,
                          int protocol,
                          unsigned int flags);
void io_uring_prep_socket_direct(struct io_uring_sqe *sqe,
                                 int domain,
                                 int type,
                                 int protocol,
                                 unsigned int file_index,
                                 unsigned int flags);
void io_uring_prep_socket_direct_alloc(struct io_uring_sqe *sqe,
                                 int domain,
                                 int type,
                                 int protocol,
                                 unsigned int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_prep_socket</b>(3) function prepares a socket creation request. The submission queue entry <i>sqe</i> is setup to use the communication domain defined by <i>domain</i> and use the communication type defined by <i>type</i> and the protocol set by <i>protocol</i>. The <i>flags</i> argument are currently unused.</p>
<p>The <b>io_uring_prep_socket_direct</b>(3) helper works just like <b>io_uring_prep_socket</b>(3), except it maps the socket to a direct descriptor rather than return a normal file descriptor. The <i>file_index</i> argument should be set to the slot that should be used for this socket.</p>
<p>The <b>io_uring_prep_socket_direct_alloc</b>(3) helper works just like <b>io_uring_prep_socket_direct</b>(3), except it allocates a new direct descriptor rather than pass a free slot in. It is equivalent to using <b>io_uring_prep_socket_direct</b>(3) with <b>IORING_FILE_INDEX_ALLOC</b> as the <i>file_index .</i> Upon completion, the <i>res</i> field of the CQE will return the direct slot that was allocated for the socket.</p>
<p>If the direct variants are used, the application must first have registered a file table using <b>io_uring_register_files</b>(3) of the appropriate size. Once registered, a direct socket request may use any entry in that table, as long as it is within the size of the registered table. If a specified entry already contains a file, the file will first be removed from the table and closed. It's consistent with the behavior of updating an existing file with <b>io_uring_register_files_update</b>(3).</p>
<p>For a direct descriptor socket request, the <i>file_index</i> argument can be set to <b>IORING_FILE_INDEX_ALLOC</b>, In this case a free entry in io_uring file table will be used automatically and the file index will be returned as CQE <i>res</i>. <b>-ENFILE</b> is otherwise returned if there is no free entries in the io_uring file table.</p>
<p>These functions prepare an async <b><a href="/docs/linux/man/2-socket/">socket</a></b>(2) request. See that man page for details.</p>
 <h2>RETURN VALUE</h2>
<p>None</p> <h2>ERRORS</h2>
<p>The CQE <i>res</i> field will contain the result of the operation. See the related man page for details on possible values. Note that where synchronous system calls will return <b>-1</b> on failure and set <i>errno</i> to the actual error value, io_uring never uses <i>errno</i>. Instead it returns the negated <i>errno</i> directly in the CQE <i>res</i> field.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_get_sqe</b>(3), <b>io_uring_submit</b>(3), <b><a href="/docs/linux/man/2-socket/">socket</a></b>(2)</p>
