---
title: "io_uring_register_files_update_tag(3)"
name: "io_uring_register_files_update_tag"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_register_files_update_tag/"
description: "io_uring_register_files – register file descriptors"
---

<p>io_uring_register_files – register file descriptors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_register_files(struct io_uring *ring,
                            const int *files,
                            unsigned nr_files);
int io_uring_register_files_tags(struct io_uring *ring,
                                 const int *files,
                                 const __u64 *tags,
                                 unsigned nr);
int io_uring_register_files_sparse(struct io_uring *ring,
                                   unsigned nr_files);
int io_uring_register_files_update(struct io_uring *ring,
                                   unsigned off,
                                   const int *files,
                                   unsigned nr_files);
int io_uring_register_files_update_tag(struct io_uring *ring,
                                   unsigned off,
                                   const int *files,
                                   const __u64 *tags,
                                   unsigned nr_files);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_register_files</b>(3) function registers <i>nr_files</i> number of file descriptors defined by the array <i>files</i> belonging to the <i>ring</i> for subsequent operations.</p>
<p>The <b>io_uring_register_files_tags</b>(3) function behaves the same as <b>io_uring_register_files</b>(3) function but additionally takes <i>tags</i> parameter. See <b>IORING_REGISTER_BUFFERS2</b> for the resource tagging description.</p>
<p>The <b>io_uring_register_files_sparse</b>(3) function registers an empty file table of <i>nr_files</i> number of file descriptors. These files must be updated before use, using eg <b>io_uring_register_files_update_tag</b>(3). Note that if the size of the sparse table exceeds what <b>RLIMIT_NOFILE</b> allows, then <b>io_uring_register_files_sparse</b>(3) will attempt to raise the limit using <b>setrlimit (2)</b> and retry the operation. If the registration fails after doing that, then an error will be returned. The sparse variant is available in kernels 5.19 and later.</p>
<p>Registering a file table is a prerequisite for using any request that uses direct descriptors.</p>
<p>Registered files have less overhead per operation than normal files. This is due to the kernel grabbing a reference count on a file when an operation begins, and dropping it when it's done. When the process file table is shared, for example if the process has ever created any threads, then this cost goes up even more. Using registered files reduces the overhead of file reference management across requests that operate on a file.</p>
<p>The <b>io_uring_register_files_update</b>(3) function updates existing registered files. The <i>off</i> is offset on which to start the update <i>nr_files</i> number of files defined by the array <i>files</i> belonging to the <i>ring</i>.</p>
<p>The <b>io_uring_register_files_update_tag</b>(3) function behaves the same as <b>io_uring_register_files_update</b>(3) function but additionally takes <i>tags</i> parameter. See <b>IORING_REGISTER_BUFFERS2</b> for the resource tagging description.</p>
 <h2>RETURN VALUE</h2>
<p>On success <b>io_uring_register_files</b>(3), <b>io_uring_register_files_tags</b>(3) and <b>io_uring_register_files_sparse</b>(3) return 0. <b>io_uring_register_files_update</b>(3) and <b>io_uring_register_files_update_tag</b>(3) return number of files updated. On failure they return <b>-errno</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-io_uring_register/">io_uring_register</a></b>(2), <b>io_uring_get_sqe</b>(3), <b>io_uring_unregister_files</b>(3)</p>
