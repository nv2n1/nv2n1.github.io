---
title: "archive_read_open(3)"
name: "archive_read_open"
section: "3"
letter: "a"
url: "/docs/linux/man/3-archive_read_open/"
description: "archive_read_open, archive_read_open2, archive_read_open_fd, archive_read_open_FILE, archive_read_open_filename, archive_read_open_filenames, archive_read_open_memory – functions for reading streaming archives"
---

<p><code>archive_read_open</code>, <code>archive_read_open2</code>, <code>archive_read_open_fd</code>, <code>archive_read_open_FILE</code>, <code>archive_read_open_filename</code>, <code>archive_read_open_filenames</code>, <code>archive_read_open_memory</code> – functions for reading streaming archives</p> <h2>LIBRARY</h2>
<p>Streaming Archive Library (libarchive, -larchive)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;archive.h&gt;
int
archive_read_open(struct archive *, void *client_data, archive_open_callback *, archive_read_callback *, archive_close_callback *);
int
archive_read_open2(struct archive *, void *client_data, archive_open_callback *, archive_read_callback *, archive_skip_callback *, archive_close_callback *);
int
archive_read_open_FILE(struct archive *, FILE *file);
int
archive_read_open_fd(struct archive *, int fd, size_t block_size);
int
archive_read_open_filename(struct archive *, const char *filename, size_t block_size);
int
archive_read_open_filenames(struct archive *, const char **filenames, size_t block_size);
int
archive_read_open_memory(struct archive *, const void *buff, size_t size);</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><code>archive_read_open</code>()</dt> 
<dd>The same as <code>archive_read_open2</code>(), except that the skip callback is assumed to be <code>NULL</code>.</dd> 
<dt><code>archive_read_open2</code>()</dt> 
<dd>Freeze the settings, open the archive, and prepare for reading entries. This is the most generic version of this call, which accepts four callback functions. Most clients will want to use <code>archive_read_open_filename</code>(), <code>archive_read_open_FILE</code>(), <code>archive_read_open_fd</code>(), or <code>archive_read_open_memory</code>() instead. The library invokes the client-provided functions to obtain raw bytes from the archive.</dd> 
<dt><code>archive_read_open_FILE</code>()</dt> 
<dd>Like <code>archive_read_open</code>(), except that it accepts a <var>FILE *</var> pointer. This function should not be used with tape drives or other devices that require strict I/O blocking.</dd> 
<dt><code>archive_read_open_fd</code>()</dt> 
<dd>Like <code>archive_read_open</code>(), except that it accepts a file descriptor and block size rather than a set of function pointers. Note that the file descriptor will not be automatically closed at end-of-archive. This function is safe for use with tape drives or other blocked devices.</dd> 
<dt><code>archive_read_open_file</code>()</dt> 
<dd>This is a deprecated synonym for <code>archive_read_open_filename</code>().</dd> 
<dt><code>archive_read_open_filename</code>()</dt> 
<dd>Like <code>archive_read_open</code>(), except that it accepts a simple filename and a block size. A NULL filename represents standard input. This function is safe for use with tape drives or other blocked devices.</dd> 
<dt><code>archive_read_open_filenames</code>()</dt> 
<dd>Like <code>archive_read_open</code>(), except that it accepts a NULL-terminated array of filenames to open in sequence (as would be created by the <a href="/docs/linux/man/1-split/">split</a>(1) command) and a block size. A NULL filename at the beginning of the array represents standard input. This function is safe for use with tape drives or other blocked devices.</dd> 
<dt><code>archive_read_open_memory</code>()</dt> 
<dd>Like <code>archive_read_open</code>(), except that it accepts a pointer and size of a block of memory containing the archive data.</dd>
</dl>
<p>A complete description of the struct archive and struct archive_entry objects can be found in the overview manual page for libarchive(3).</p> <h2>CLIENT CALLBACKS</h2>
<p>The callback functions must match the following prototypes:</p>
<ul> <li><var>typedef la_ssize_t</var> <code>archive_read_callback</code>(<var>struct archive *</var>, <var>void *client_data</var>, <var>const void **buffer</var>);</li> <li><var>typedef la_int64_t</var> <code>archive_skip_callback</code>(<var>struct archive *</var>, <var>void *client_data</var>, <var>off_t request</var>);</li> <li><var>typedef int</var> <code>archive_open_callback</code>(<var>struct archive *</var>, <var>void *client_data</var>)</li> <li><var>typedef int</var> <code>archive_close_callback</code>(<var>struct archive *</var>, <var>void *client_data</var>)</li>
</ul>
<p>The open callback is invoked by <code>archive_open</code>(). It should return <code>ARCHIVE_OK</code> if the underlying file or data source is successfully opened. If the open fails, it should call <code>archive_set_error</code>() to register an error code and message and return <code>ARCHIVE_FATAL</code>.</p>
<p>The read callback is invoked whenever the library requires raw bytes from the archive. The read callback should read data into a buffer, set the <code>const void **buffer</code> argument to point to the available data, and return a count of the number of bytes available. The library will invoke the read callback again only after it has consumed this data. The library imposes no constraints on the size of the data blocks returned. On end-of-file, the read callback should return zero. On error, the read callback should invoke <code>archive_set_error</code>() to register an error code and message and return -1.</p>
<p>The skip callback is invoked when the library wants to ignore a block of data. The return value is the number of bytes actually skipped, which may differ from the request. If the callback cannot skip data, it should return zero. If the skip callback is not provided (the function pointer is <code>NULL ),</code> the library will invoke the read function instead and simply discard the result. A skip callback can provide significant performance gains when reading uncompressed archives from slow disk drives or other media that can skip quickly.</p>
<p>The close callback is invoked by archive_close when the archive processing is complete. The callback should return <code>ARCHIVE_OK</code> on success. On failure, the callback should invoke <code>archive_set_error</code>() to register an error code and message and return <code>ARCHIVE_FATAL</code>.</p> <h2>RETURN VALUES</h2>
<p>These functions return <code>ARCHIVE_OK</code> on success, or <code>ARCHIVE_FATAL</code>.</p> <h2>ERRORS</h2>
<p>Detailed error codes and textual descriptions are available from the <code>archive_errno</code>() and <code>archive_error_string</code>() functions.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-tar/">tar</a>(1), archive_read(3), archive_read_data(3), archive_read_filter(3), archive_read_format(3), archive_read_set_options(3), archive_util(3), libarchive(3), <a href="/docs/linux/man/5-tar/">tar</a>(5)</p>
