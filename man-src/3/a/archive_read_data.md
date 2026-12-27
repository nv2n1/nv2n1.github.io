---
title: "archive_read_data(3)"
name: "archive_read_data"
section: "3"
letter: "a"
url: "/docs/linux/man/3-archive_read_data/"
description: "archive_read_data, archive_read_data_block, archive_read_data_skip, archive_read_data_into_fd – functions for reading streaming archives"
---

<p><code>archive_read_data</code>, <code>archive_read_data_block</code>, <code>archive_read_data_skip</code>, <code>archive_read_data_into_fd</code> – functions for reading streaming archives</p> <h2>LIBRARY</h2>
<p>Streaming Archive Library (libarchive, -larchive)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;archive.h&gt;
la_ssize_t
archive_read_data(struct archive *, void *buff, size_t len);
int
archive_read_data_block(struct archive *, const void **buff, size_t *len, off_t *offset);
int
archive_read_data_skip(struct archive *);
int
archive_read_data_into_fd(struct archive *, int fd);</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><code>archive_read_data</code>()</dt> 
<dd>Read data associated with the header just read. Internally, this is a convenience function that calls <code>archive_read_data_block</code>() and fills any gaps with nulls so that callers see a single continuous stream of data.</dd> 
<dt><code>archive_read_data_block</code>()</dt> 
<dd>Return the next available block of data for this entry. Unlike <code>archive_read_data</code>(), the <code>archive_read_data_block</code>() function avoids copying data and allows you to correctly handle sparse files, as supported by some archive formats. The library guarantees that offsets will increase and that blocks will not overlap. Note that the blocks returned from this function can be much larger than the block size read from disk, due to compression and internal buffer optimizations.</dd> 
<dt><code>archive_read_data_skip</code>()</dt> 
<dd>A convenience function that repeatedly calls <code>archive_read_data_block</code>() to skip all of the data for this archive entry. Note that this function is invoked automatically by <code>archive_read_next_header2</code>() if the previous entry was not completely consumed.</dd> 
<dt><code>archive_read_data_into_fd</code>()</dt> 
<dd>A convenience function that repeatedly calls <code>archive_read_data_block</code>() to copy the entire entry to the provided file descriptor.</dd>
</dl> <h2>RETURN VALUES</h2>
<p>Most functions return zero on success, non-zero on error. The possible return codes include: <code>ARCHIVE_OK</code> (the operation succeeded), <code>ARCHIVE_WARN</code> (the operation succeeded but a non-critical error was encountered), <code>ARCHIVE_EOF</code> (end-of-archive was encountered), <code>ARCHIVE_RETRY</code> (the operation failed but can be retried), and <code>ARCHIVE_FATAL</code> (there was a fatal error; the archive should be closed immediately).</p>
<p><code>archive_read_data</code>() returns a count of bytes actually read or zero at the end of the entry. On error, a value of <code>ARCHIVE_FATAL</code>, <code>ARCHIVE_WARN</code>, or <code>ARCHIVE_RETRY</code> is returned.</p> <h2>ERRORS</h2>
<p>Detailed error codes and textual descriptions are available from the <code>archive_errno</code>() and <code>archive_error_string</code>() functions.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-tar/">tar</a>(1), archive_read(3), archive_read_extract(3), archive_read_filter(3), archive_read_format(3), archive_read_header(3), archive_read_open(3), archive_read_set_options(3), archive_util(3), libarchive(3), <a href="/docs/linux/man/5-tar/">tar</a>(5)</p>
