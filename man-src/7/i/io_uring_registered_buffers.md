---
title: "io_uring_registered_buffers(7)"
name: "io_uring_registered_buffers"
section: "7"
letter: "i"
url: "/docs/linux/man/7-io_uring_registered_buffers/"
description: "io_uring_registered_buffers – io_uring registered buffers overview"
---

<p>io_uring_registered_buffers – io_uring registered buffers overview</p> <h2>DESCRIPTION</h2>
<p>Registered buffers are a performance optimization feature of <b>io_uring</b> that allows applications to pre-register a set of buffers with the kernel. When buffers are registered, the kernel pins the memory and creates long-term mappings, eliminating the overhead of mapping and unmapping buffer memory for each I/O operation.</p> <h3>Why use registered buffers?</h3>
<p>For every I/O operation that transfers data between user space and the kernel, the kernel must perform several operations on the buffer memory:</p>
<ul> <li>Verify the memory is accessible to the process</li> <li>Pin the pages in memory to prevent them from being swapped out</li> <li>Set up kernel mappings to access the memory</li>
</ul>
<p>These operations, while individually fast, add up when performing many small I/O operations. By registering buffers once upfront, these costs are paid only once, and subsequent I/O operations can use the pre-mapped buffers directly.</p>
<p>Registered buffers are most beneficial for applications that:</p>
<ul> <li>Perform many small I/O operations</li> <li>Reuse the same buffers repeatedly</li> <li>Need the lowest possible per-I/O overhead</li>
</ul> <h3>Registering buffers</h3>
<p>Buffers are registered using <b>io_uring_register_buffers</b>(3) or <b>io_uring_register_buffers_tags</b>(3). The buffers are described using an array of <i>struct iovec</i> structures:</p>

<pre>struct iovec iovecs[2];
iovecs[0].iov_base = buf1;
iovecs[0].iov_len = 4096;
iovecs[1].iov_base = buf2;
iovecs[1].iov_len = 8192;
ret = io_uring_register_buffers(ring, iovecs, 2);
</pre><p>The buffers must be anonymous memory (allocated via <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) with <b>MAP_ANONYMOUS</b>, or similar). File-backed memory is not supported.</p>
<p>There is a limit of 1 GiB per individual buffer. Huge pages are supported and the entire huge page will be pinned even if only part of it is used.</p>
<p>The buffers are charged against the user's <b>RLIMIT_MEMLOCK</b> resource limit on kernels before 5.12. On kernel 5.12 and later with <b>IORING_FEAT_NATIVE_WORKERS</b> support, cgroup memory accounting is used instead and no memlock limit applies.</p>
<p>Unless running as root, if buffer registration fails with <b>ENOMEM</b>, the memlock limit may need to be increased. The current limit can be checked with:</p>

<pre>ulimit -l
</pre><p>The limit can be increased for the current shell session with:</p>

<pre>ulimit -l unlimited
</pre><p>For a permanent change, edit <i>/etc/security/limits.conf</i> or use <b><a href="/docs/linux/man/2-setrlimit/">setrlimit</a></b>(2) programmatically with <b>RLIMIT_MEMLOCK</b>.</p> <h3>Using registered buffers</h3>
<p>To use a registered buffer in an I/O operation, use the fixed buffer variants of the prep functions:</p>
<ul> <li><b>io_uring_prep_read_fixed</b>(3) instead of <b>io_uring_prep_read</b>(3)</li> <li><b>io_uring_prep_write_fixed</b>(3) instead of <b>io_uring_prep_write</b>(3)</li> <li><b>io_uring_prep_readv_fixed</b>(3) instead of <b>io_uring_prep_readv</b>(3)</li> <li><b>io_uring_prep_writev_fixed</b>(3) instead of <b>io_uring_prep_writev</b>(3)</li>
</ul>
<p>Zero-copy send operations can also use registered buffers:</p>
<ul> <li><b>io_uring_prep_send_zc</b>(3) with <b>IORING_RECVSEND_FIXED_BUF</b></li> <li><b>io_uring_prep_sendmsg_zc</b>(3) with <b>IORING_RECVSEND_FIXED_BUF</b></li>
</ul>
<p>These functions take a <i>buf_index</i> parameter that specifies which registered buffer to use (0-indexed into the array passed to <b>io_uring_register_buffers</b>(3)).</p>
<p>The memory range used for the I/O operation must fall within the bounds of the registered buffer. It is valid to use only a portion of a registered buffer for an operation.</p>

<pre>/* Use first 1024 bytes of registered buffer 0 */
io_uring_prep_read_fixed(sqe, fd, buf1, 1024, offset, 0);
/* Use registered buffer 1 */
io_uring_prep_write_fixed(sqe, fd, buf2, 2048, offset, 1);
</pre><h3>Sparse buffer registration</h3>
<p>Applications can register a sparse buffer table using <b>io_uring_register_buffers_sparse</b>(3). This creates a table with empty slots that can be filled in later using <b>io_uring_register_buffers_update_tag</b>(3). This is useful when the full set of buffers is not known at registration time.</p>

<pre>/* Create sparse table with 10 slots */
ret = io_uring_register_buffers_sparse(ring, 10);
/* Later, fill in slot 3 */
struct iovec iov = { .iov_base = buf, .iov_len = 4096 };
ret = io_uring_register_buffers_update_tag(ring, 3, &amp;iov, NULL, 1);
</pre><h3>Buffer tagging</h3>
<p>When using <b>io_uring_register_buffers_tags</b>(3) or <b>io_uring_register_buffers_update_tag</b>(3), each buffer can be associated with a tag value. When a buffer is unregistered (either explicitly or by replacing it), and there are no more in-flight operations using that buffer, a completion queue entry is posted with <i>user_data</i> set to the tag value and all other fields zeroed.</p>
<p>This allows applications to know when it is safe to free or reuse the buffer memory.</p> <h3>Updating registered buffers</h3>
<p>Registered buffers can be updated in place using <b>io_uring_register_buffers_update_tag</b>(3). This can:</p>
<ul> <li>Replace an existing buffer with a new one</li> <li>Fill in a sparse slot</li> <li>Remove a buffer by setting the iovec to zero length</li>
</ul>
<p>Updating buffers does not immediately free resources. The old buffer remains valid until all in-flight operations complete.</p> <h3>Unregistering buffers</h3>
<p>Buffers are unregistered using <b>io_uring_unregister_buffers</b>(3). This releases all registered buffers. Buffers are also automatically unregistered when the io_uring instance is destroyed.</p>
<p>Applications do not need to explicitly unregister buffers before shutting down the ring. However, page unpinning may happen asynchronously, so pages may not be immediately available after ring destruction.</p> <h3>Cloning buffers</h3>
<p>Registered buffers can be cloned from one ring to another using <b>io_uring_clone_buffers</b>(3) or <b>io_uring_clone_buffers_offset</b>(3). This allows multiple rings to share the same set of registered buffers without re-registering them.</p> <h2>NOTES</h2>
<ul> <li>Registered buffers provide the most benefit for small, frequent I/O operations where the per-operation overhead is significant.</li> <li>For large I/O operations, the buffer mapping overhead is small relative to the actual I/O time, so registered buffers may not provide much benefit.</li> <li>The maximum number of registered buffers is limited by available kernel memory and the <b>RLIMIT_MEMLOCK</b> limit (on older kernels).</li> <li>Registered buffers cannot be used with provided buffer rings (<b>IOSQE_BUFFER_SELECT</b>). These are separate mechanisms for different use cases.</li>
</ul> <h2>SEE ALSO</h2>
<p><b>io_uring</b>(7), <b>io_uring_registered_files</b>(7), <b><a href="/docs/linux/man/2-setrlimit/">setrlimit</a></b>(2), <b>io_uring_register_buffers</b>(3), <b>io_uring_register_buffers_tags</b>(3), <b>io_uring_register_buffers_sparse</b>(3), <b>io_uring_register_buffers_update_tag</b>(3), <b>io_uring_unregister_buffers</b>(3), <b>io_uring_prep_read_fixed</b>(3), <b>io_uring_prep_write_fixed</b>(3), <b>io_uring_prep_send_zc</b>(3), <b>io_uring_prep_sendmsg_zc</b>(3), <b>io_uring_clone_buffers</b>(3)</p>
