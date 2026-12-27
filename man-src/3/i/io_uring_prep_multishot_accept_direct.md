---
title: "io_uring_prep_multishot_accept_direct(3)"
name: "io_uring_prep_multishot_accept_direct"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_prep_multishot_accept_direct/"
description: "io_uring_prep_accept – prepare an accept request"
---

<p>io_uring_prep_accept – prepare an accept request</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/socket.h&gt;
#include &lt;liburing.h&gt;
void io_uring_prep_accept(struct io_uring_sqe *sqe,
                          int sockfd,
                          struct sockaddr *addr,
                          socklen_t *addrlen,
                          int flags);
void io_uring_prep_accept_direct(struct io_uring_sqe *sqe,
                                 int sockfd,
                                 struct sockaddr *addr,
                                 socklen_t *addrlen,
                                 int flags,
                                 unsigned int file_index);
void io_uring_prep_multishot_accept(struct io_uring_sqe *sqe,
                                    int sockfd,
                                    struct sockaddr *addr,
                                    socklen_t *addrlen,
                                    int flags);
void io_uring_prep_multishot_accept_direct(struct io_uring_sqe *sqe,
                                           int sockfd,
                                           struct sockaddr *addr,
                                           socklen_t *addrlen,
                                           int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_prep_accept</b>(3) function and its three variants prepare an accept request similar to <b><a href="/docs/linux/man/2-accept4/">accept4</a></b>(2). The submission queue entry <i>sqe</i> is setup to use the file descriptor <i>sockfd</i> to start accepting a connection request described by the socket address at <i>addr</i> and of structure length <i>addrlen</i> and using modifier flags in <i>flags</i>.</p>
<p>The three variants allow combining the direct file table and multishot features.</p>
<p>Direct descriptors are io_uring private file descriptors. They avoid some of the overhead associated with thread shared file tables and can be used in any io_uring request that takes a file descriptor. The two direct variants here create such direct descriptors. Subsequent to their creation, they can be used by setting <b>IOSQE_FIXED_FILE</b> in the SQE <i>flags</i> member, and setting the SQE <i>fd</i> field to the direct descriptor value rather than the regular file descriptor. Direct descriptors are managed like registered files.</p>
<p>To use an accept direct variant, the application must first have registered a file table of a desired size using <b>io_uring_register_files</b>(3) or <b>io_uring_register_files_sparse</b>(3). Once registered, <b>io_uring_prep_accept_direct</b>(3) allows an entry in that table to be specifically selected through the <i>file_index</i> argument. If the specified entry already contains a file, the file will first be removed from the table and closed, consistent with the behavior of updating an existing file with <b>io_uring_register_files_update</b>(3). <i>file_index</i> can also be set to <b>IORING_FILE_INDEX_ALLOC</b> for this variant and an unused table index will be dynamically chosen and returned. Likewise, <b>io_uring_prep_multishot_accept_direct</b> will have an unused table index dynamically chosen and returned for each connection accepted. If both forms of direct selection will be employed, specific and dynamic, see <b>io_uring_register_file_alloc_range</b>(3) for setting up the table so dynamically chosen entries are made against a different range than that targeted by specific requests.</p>
<p>Note that old kernels don't check the SQE <i>file_index</i> field meaning applications cannot rely on a <b>-EINVAL</b> CQE <i>res</i> being returned when the kernel is too old because older kernels may not recognize they are being asked to use a direct table slot.</p>
<p>When a direct descriptor accept request asks for a table slot to be dynamically chosen but there are no free entries, <b>-ENFILE</b> is returned as the CQE <i>res</i>.</p>
<p>The multishot variants allow an application to issue a single accept request, which will repeatedly trigger a CQE when a connection request comes in. Like other multishot type requests, the application should look at the CQE <i>flags</i> and see if <b>IORING_CQE_F_MORE</b> is set on completion as an indication of whether or not the accept request will generate further CQEs. Note that for the multishot variants, setting <b>addr</b> and <b>addrlen</b> may not make a lot of sense, as the same value would be used for every accepted connection. This means that the data written to <b>addr</b> may be overwritten by a new connection before the application has had time to process a past connection. If the application knows that a new connection cannot come in before a previous one has been processed, it may be used as expected. The multishot variants are available since 5.19.</p>
<p>See the man page <b><a href="/docs/linux/man/2-accept4/">accept4</a></b>(2) for details of the accept function itself.</p>
 <h2>RETURN VALUE</h2>
<p>None</p> <h2>ERRORS</h2>
<p>The CQE <i>res</i> field will contain the result of the operation.</p>
<p><b>io_uring_prep_accept</b>(3) generates the installed file descriptor as its result.</p>
<p><b>io_uring_prep_accept_direct</b>(3) and <i>file_index</i> set to a specific direct descriptor generates <b>0</b> on success. The caller must remember which direct descriptor was picked for this request.</p>
<p><b>io_uring_prep_accept_direct</b>(3) and <i>file_index</i> set to <b>IORING_FILE_INDEX_ALLOC</b> generates the dynamically chosen direct descriptor.</p>
<p><b>io_uring_prep_multishot_accept</b>(3) generates the installed file descriptor in each result.</p>
<p><b>io_uring_prep_multishot_accept_direct</b>(3), generates the dynamically chosen direct descriptor in each result.</p>
<p>Note that where synchronous system calls will return <b>-1</b> on failure and set <i>errno</i> to the actual error value, io_uring never uses <i>errno</i>. Instead it generates the negated <i>errno</i> directly in the CQE <i>res</i> field.</p> <h2>NOTES</h2>
<p>As with any request that passes in data in a struct, that data must remain valid until the request has been successfully submitted. It need not remain valid until completion. Once a request has been submitted, the in-kernel state is stable. Very early kernels (5.4 and earlier) required state to be stable until the completion occurred. Applications can test for this behavior by inspecting the <b>IORING_FEAT_SUBMIT_STABLE</b> flag passed back from <b>io_uring_queue_init_params</b>(3).</p>
<p>Note that the direct versions of accept do not accept <b>SOCK_CLOEXEC ,</b> and setting that flag will result in an <b>-EINVAL</b> error in the CQE.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_get_sqe</b>(3), <b>io_uring_submit</b>(3), <b>io_uring_register_files</b>(3), <b>io_uring_register_files_sparse</b>(3), <b>io_uring_register_file_alloc_range</b>(3), <b><a href="/docs/linux/man/2-io_uring_register/">io_uring_register</a></b>(2), <b><a href="/docs/linux/man/2-accept4/">accept4</a></b>(2)</p>
