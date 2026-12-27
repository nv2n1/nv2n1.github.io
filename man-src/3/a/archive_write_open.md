---
title: "archive_write_open(3)"
name: "archive_write_open"
section: "3"
letter: "a"
url: "/docs/linux/man/3-archive_write_open/"
description: "archive_write_open, archive_write_open2, archive_write_open_fd, archive_write_open_FILE, archive_write_open_filename, archive_write_open_memory – functions for creating archives"
---

<p><code>archive_write_open</code>, <code>archive_write_open2</code>, <code>archive_write_open_fd</code>, <code>archive_write_open_FILE</code>, <code>archive_write_open_filename</code>, <code>archive_write_open_memory</code> – functions for creating archives</p> <h2>LIBRARY</h2>
<p>Streaming Archive Library (libarchive, -larchive)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;archive.h&gt;
int
archive_write_open(struct archive *, void *client_data, archive_open_callback *, archive_write_callback *, archive_close_callback *);
int
archive_write_open2(struct archive *, void *client_data, archive_open_callback *, archive_write_callback *, archive_close_callback *, archive_free_callback *);
int
archive_write_open_fd(struct archive *, int fd);
int
archive_write_open_FILE(struct archive *, FILE *file);
int
archive_write_open_filename(struct archive *, const char *filename);
int
archive_write_open_memory(struct archive *, void *buffer, size_t bufferSize, size_t *outUsed);</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><code>archive_write_open</code>()</dt> 
<dd>Freeze the settings, open the archive, and prepare for writing entries. This is the most generic form of this function, which accepts pointers to three callback functions which will be invoked by the compression layer to write the constructed archive. This does not alter the default archive padding.</dd> 
<dt><code>archive_write_open2</code>()</dt> 
<dd>Same as <code>archive_write_open</code>() with an additional fourth free callback. This function should be preferred to <code>archive_write_open</code>().</dd> 
<dt><code>archive_write_open_fd</code>()</dt> 
<dd>A convenience form of <code>archive_write_open</code>() that accepts a file descriptor. The <code>archive_write_open_fd</code>() function is safe for use with tape drives or other block-oriented devices.</dd> 
<dt><code>archive_write_open_FILE</code>()</dt> 
<dd>A convenience form of <code>archive_write_open</code>() that accepts a <var>FILE *</var> pointer. Note that <code>archive_write_open_FILE</code>() is not safe for writing to tape drives or other devices that require correct blocking.</dd> 
<dt><code>archive_write_open_file</code>()</dt> 
<dd>A deprecated synonym for <code>archive_write_open_filename</code>().</dd> 
<dt><code>archive_write_open_filename</code>()</dt> 
<dd>A convenience form of <code>archive_write_open</code>() that accepts a filename. A NULL argument indicates that the output should be written to standard output; an argument of “-” will open a file with that name. If you have not invoked <code>archive_write_set_bytes_in_last_block</code>(), then <code>archive_write_open_filename</code>() will adjust the last-block padding depending on the file: it will enable padding when writing to standard output or to a character or block device node, it will disable padding otherwise. You can override this by manually invoking <code>archive_write_set_bytes_in_last_block</code>() before calling <code>archive_write_open2</code>(). The <code>archive_write_open_filename</code>() function is safe for use with tape drives or other block-oriented devices.</dd> 
<dt><code>archive_write_open_memory</code>()</dt> 
<dd>A convenience form of <code>archive_write_open2</code>() that accepts a pointer to a block of memory that will receive the archive. The final <var>size_t *</var> argument points to a variable that will be updated after each write to reflect how much of the buffer is currently in use. You should be careful to ensure that this variable remains allocated until after the archive is closed. This function will disable padding unless you have specifically set the block size.</dd>
</dl>
<p>More information about the <var>struct archive</var> object and the overall design of the library can be found in the libarchive(3) overview.</p>
<p>Note that the convenience forms above vary in how they block the output. See archive_write_blocksize(3) if you need to control the block size used for writes or the end-of-file padding behavior.</p> <h2>CLIENT CALLBACKS</h2>
<p>To use this library, you will need to define and register callback functions that will be invoked to write data to the resulting archive. These functions are registered by calling <code>archive_write_open2</code>():</p>
<ul> <li><var>typedef int</var> <code>archive_open_callback</code>(<var>struct archive *</var>, <var>void *client_data</var>)</li>
</ul>
<p>The open callback is invoked by <code>archive_write_open</code>(). It should return <code>ARCHIVE_OK</code> if the underlying file or data source is successfully opened. If the open fails, it should call <code>archive_set_error</code>() to register an error code and message and return <code>ARCHIVE_FATAL</code>. Please note that if open fails, close is not called and resources must be freed inside the open callback or with the free callback.</p>
<ul> <li><var>typedef la_ssize_t</var> <code>archive_write_callback</code>(<var>struct archive *</var>, <var>void *client_data</var>, <var>const void *buffer</var>, <var>size_t length</var>);</li>
</ul>
<p>The write callback is invoked whenever the library needs to write raw bytes to the archive. For correct blocking, each call to the write callback function should translate into a single <a href="/docs/linux/man/2-write/">write</a>(2) system call. This is especially critical when writing archives to tape drives. On success, the write callback should return the number of bytes actually written. On error, the callback should invoke <code>archive_set_error</code>() to register an error code and message and return -1.</p>
<ul> <li><var>typedef int</var> <code>archive_close_callback</code>(<var>struct archive *</var>, <var>void *client_data</var>)</li>
</ul>
<p>The close callback is invoked by archive_close when the archive processing is complete. If the open callback fails, the close callback is not invoked. The callback should return <code>ARCHIVE_OK</code> on success. On failure, the callback should invoke <code>archive_set_error</code>() to register an error code and message and return <code>ARCHIVE_FATAL</code>.</p>
<ul> <li><var>typedef int</var> <code>archive_free_callback</code>(<var>struct archive *</var>, <var>void *client_data</var>)</li>
</ul>
<p>The free callback is always invoked on archive_free. The return code of this callback is not processed.</p>
<p>Note that if the client-provided write callback function returns a non-zero value, that error will be propagated back to the caller through whatever API function resulted in that call, which may include <code>archive_write_header</code>(), <code>archive_write_data</code>(), <code>archive_write_close</code>(), <code>archive_write_finish</code>(), or <code>archive_write_free</code>(). The client callback can call <code>archive_set_error</code>() to provide values that can then be retrieved by <code>archive_errno</code>() and <code>archive_error_string</code>().</p> <h2>RETURN VALUES</h2>
<p>These functions return <code>ARCHIVE_OK</code> on success, or <code>ARCHIVE_FATAL</code>.</p> <h2>ERRORS</h2>
<p>Detailed error codes and textual descriptions are available from the <code>archive_errno</code>() and <code>archive_error_string</code>() functions.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-tar/">tar</a>(1), archive_write(3), archive_write_blocksize(3), archive_write_filter(3), archive_write_format(3), archive_write_new(3), archive_write_set_options(3), libarchive(3), <a href="/docs/linux/man/5-cpio/">cpio</a>(5), <a href="/docs/linux/man/5-mtree/">mtree</a>(5), <a href="/docs/linux/man/5-tar/">tar</a>(5)</p>
