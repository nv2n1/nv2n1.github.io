---
title: "io_uring_registered_files(7)"
name: "io_uring_registered_files"
section: "7"
letter: "i"
url: "/docs/linux/man/7-io_uring_registered_files/"
description: "io_uring_registered_files – io_uring registered files overview"
---

<p>io_uring_registered_files – io_uring registered files overview</p> <h2>DESCRIPTION</h2>
<p>Registered files (also known as fixed files) are a performance optimization feature of <b>io_uring</b> that allows applications to pre-register a set of file descriptors with the kernel. When files are registered, the kernel takes a reference to each file, avoiding the overhead of looking up file descriptors and taking references for each I/O operation.</p> <h3>Why use registered files?</h3>
<p>For every I/O operation that uses a file descriptor, the kernel must:</p>
<ul> <li>Look up the file descriptor in the process's file descriptor table</li> <li>Take a reference to the file to ensure it remains valid during the operation</li> <li>Release the reference when the operation completes</li>
</ul>
<p>For applications performing many I/O operations, especially on threaded applications where the file table is shared (making reference counting more expensive), these overheads accumulate. By registering files once, the reference is held for the lifetime of the registration, and operations can use the file directly without per-operation lookups or reference counting.</p>
<p>Registered files are most beneficial for applications that:</p>
<ul> <li>Perform many I/O operations on the same set of files</li> <li>Are multi-threaded (where file table operations are more expensive)</li> <li>Need the lowest possible per-I/O overhead</li>
</ul> <h3>Registering files</h3>
<p>Files are registered using <b>io_uring_register_files</b>(3) or <b>io_uring_register_files_tags</b>(3). The files are described using an array of file descriptors:</p>

<pre>int fds[3];
fds[0] = open(&quot;file1&quot;, O_RDONLY);
fds[1] = open(&quot;file2&quot;, O_RDONLY);
fds[2] = open(&quot;file3&quot;, O_WRONLY | O_CREAT, 0644);
ret = io_uring_register_files(ring, fds, 3);
</pre><p>Once registered, the original file descriptors can be closed if desired. The kernel holds its own references to the underlying files.</p> <h3>Using registered files</h3>
<p>To use a registered file in an I/O operation, set the <b>IOSQE_FIXED_FILE</b> flag in the SQE's <i>flags</i> field, and use the index into the registered file array (not the original file descriptor) in the <i>fd</i> field:</p>

<pre>struct io_uring_sqe *sqe = io_uring_get_sqe(ring);
io_uring_prep_read(sqe, 0, buf, len, offset);  /* index 0, not fd */
io_uring_sqe_set_flags(sqe, IOSQE_FIXED_FILE);
</pre><p>The index is 0-based into the array passed to <b>io_uring_register_files</b>(3).</p> <h3>Sparse file registration</h3>
<p>The file array can be sparse, meaning some slots can be empty. Empty slots are indicated by setting the file descriptor to -1. Applications can create a fully sparse table using <b>io_uring_register_files_sparse</b>(3) and fill in slots later:</p>

<pre>/* Create sparse table with 100 slots */
ret = io_uring_register_files_sparse(ring, 100);
/* Later, fill in slot 5 */
int fd = open(&quot;file&quot;, O_RDONLY);
ret = io_uring_register_files_update(ring, 5, &amp;fd, 1);
</pre><h3>Updating registered files</h3>
<p>Registered files can be updated using <b>io_uring_register_files_update</b>(3) or <b>io_uring_register_files_update_tag</b>(3). This can:</p>
<ul> <li>Replace an existing file with a new one</li> <li>Fill in an empty slot</li> <li>Remove a file by setting the descriptor to -1</li>
</ul>
<p>To skip updating certain slots while updating others, use the special value <b>IORING_REGISTER_FILES_SKIP</b>.</p>

<pre>int fds[3];
fds[0] = new_fd;                        /* replace slot 0 */
fds[1] = IORING_REGISTER_FILES_SKIP;    /* leave slot 1 unchanged */
fds[2] = -1;                            /* remove slot 2 */
ret = io_uring_register_files_update(ring, 0, fds, 3);
</pre><p>Updates do not require the ring to be idle on kernels 5.13 and later. On older kernels, updates would wait for in-flight operations to complete.</p> <h3>File tagging</h3>
<p>When using <b>io_uring_register_files_tags</b>(3) or <b>io_uring_register_files_update_tag</b>(3), each file can be associated with a tag value. When a file is unregistered (either explicitly or by replacement), and there are no more in-flight operations using that file, a completion queue entry is posted with <i>user_data</i> set to the tag value and all other fields zeroed.</p>
<p>This notification mechanism allows applications to know when it is safe to perform cleanup actions associated with the file.</p> <h3>Direct file descriptors</h3>
<p>Some io_uring operations can allocate file descriptors directly into the registered file table, avoiding the regular file descriptor table entirely. This is done by setting the <i>file_index</i> field in the SQE (using <b>io_uring_sqe_set_target_fixed_file</b>(3)) to the desired slot, or using <b>IORING_FILE_INDEX_ALLOC</b> to have io_uring allocate the next available slot.</p>
<p>Operations that support direct descriptors include:</p>
<ul> <li><b>IORING_OP_OPENAT</b> / <b>IORING_OP_OPENAT2</b></li> <li><b>IORING_OP_ACCEPT</b></li> <li><b>IORING_OP_SOCKET</b></li> <li><b>IORING_OP_PIPE</b></li>
</ul>
<p>When using <b>IORING_FILE_INDEX_ALLOC</b>, the application should use <b>io_uring_register_file_alloc_range</b>(3) to specify which range of the file table should be used for allocations.</p>

<pre>/* Reserve slots 50-99 for dynamic allocation */
io_uring_register_file_alloc_range(ring, 50, 50);
/* Accept with direct descriptor allocation */
struct io_uring_sqe *sqe = io_uring_get_sqe(ring);
io_uring_prep_accept_direct(sqe, listen_fd, NULL, NULL, 0,
                            IORING_FILE_INDEX_ALLOC);
</pre><p>The allocated slot index is returned in the CQE <i>res</i> field on success.</p> <h3>Closing direct descriptors</h3>
<p>Direct descriptors (files that exist only in the registered file table) can be closed using <b>IORING_OP_CLOSE</b> with the <b>IOSQE_FIXED_FILE</b> flag set, or by updating the slot to -1 using <b>io_uring_register_files_update</b>(3).</p> <h3>Unregistering files</h3>
<p>Files are unregistered using <b>io_uring_unregister_files</b>(3). This releases all registered files. Files are also automatically unregistered when the io_uring instance is destroyed.</p>
<p>Applications do not need to explicitly unregister files before shutting down the ring.</p> <h2>NOTES</h2>
<ul> <li>Registered files provide the most benefit for applications performing many operations on the same files, especially multi-threaded applications.</li> <li>Direct descriptors (files that only exist in the registered table) are not visible to operations outside io_uring, such as <b><a href="/docs/linux/man/2-read/">read</a></b>(2) or <b><a href="/docs/linux/man/2-write/">write</a></b>(2).</li> <li>The <b>IOSQE_FIXED_FILE</b> flag must be set when using a registered file index; without it, the <i>fd</i> field is interpreted as a regular file descriptor.</li> <li>It is an error to use <b>IOSQE_FIXED_FILE</b> with an index that does not correspond to a registered file.</li>
</ul> <h2>SEE ALSO</h2>
<p><b>io_uring</b>(7), <b>io_uring_registered_buffers</b>(7), <b>io_uring_register_files</b>(3), <b>io_uring_register_files_tags</b>(3), <b>io_uring_register_files_sparse</b>(3), <b>io_uring_register_files_update</b>(3), <b>io_uring_register_files_update_tag</b>(3), <b>io_uring_unregister_files</b>(3), <b>io_uring_register_file_alloc_range</b>(3)</p>
