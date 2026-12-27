---
title: "io_uring_register_file_alloc_range(3)"
name: "io_uring_register_file_alloc_range"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_register_file_alloc_range/"
description: "io_uring_register_file_alloc_range – set range for fixed file allocations"
---

<p>io_uring_register_file_alloc_range – set range for fixed file allocations</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_register_file_alloc_range(struct io_uring *ring,
                                       unsigned off,
                                       unsigned len);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_register_file_alloc_range</b>(3) function sets the allowable range for fixed file index allocations within the kernel. When requests that can instantiate a new fixed file are used with <b>IORING_FILE_INDEX_ALLOC ,</b> the application is asking the kernel to allocate a new fixed file descriptor rather than pass in a specific value for one. By default, the kernel will pick any available fixed file descriptor within the range available. Calling this function with <i>off</i> set to the starting offset and <i>len</i> set to the number of descriptors, the application can limit the allocated descriptors to that particular range. This effectively allows the application to set aside a range just for dynamic allocations, with the remainder being used for specific values.</p>
<p>The application must have registered a fixed file table upfront, e.g. through <b>io_uring_register_files</b>(3) or <b>io_uring_register_files_sparse</b>(3)<b>.</b></p>
<p>Available since 6.0.</p>
 <h2>RETURN VALUE</h2>
<p>On success <b>io_uring_register_file_alloc_range</b>(3) returns 0. On failure it returns <b>-errno</b>.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_register_files</b>(3) <b>io_uring_prep_accept_direct</b>(3) <b>io_uring_prep_openat_direct</b>(3) <b>io_uring_prep_socket_direct</b>(3)</p>
