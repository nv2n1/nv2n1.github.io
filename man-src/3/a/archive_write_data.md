---
title: "archive_write_data(3)"
name: "archive_write_data"
section: "3"
letter: "a"
url: "/docs/linux/man/3-archive_write_data/"
description: "archive_write_data, archive_write_data_block – functions for creating archives"
---

<p><code>archive_write_data</code>, <code>archive_write_data_block</code> – functions for creating archives</p> <h2>LIBRARY</h2>
<p>Streaming Archive Library (libarchive, -larchive)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;archive.h&gt;
la_ssize_t
archive_write_data(struct archive *, const void *, size_t);
la_ssize_t
archive_write_data_block(struct archive *, const void *, size_t size, int64_t offset);</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><code>archive_write_data</code>()</dt> 
<dd>Write data corresponding to the header just written.</dd> 
<dt><code>archive_write_data_block</code>()</dt> 
<dd>Write data corresponding to the header just written. This is like <code>archive_write_data</code>() except that it performs a seek on the file being written to the specified offset before writing the data. This is useful when restoring sparse files from archive formats that support sparse files. Returns number of bytes written or -1 on error. (Note: This is currently not supported for archive_write handles, only for archive_write_disk handles.</dd>
</dl> <h2>RETURN VALUES</h2>
<p>This function returns the number of bytes actually written, or a negative error code on error.</p> <h2>ERRORS</h2>
<p>Detailed error codes and textual descriptions are available from the <code>archive_errno</code>() and <code>archive_error_string</code>() functions.</p> <h2>BUGS</h2>
<p>In libarchive 3.x, this function sometimes returns zero on success instead of returning the number of bytes written. Specifically, this occurs when writing to an <var>archive_write_disk</var> handle. Clients should treat any value less than zero as an error and consider any non-negative value as success.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-tar/">tar</a>(1), archive_write_finish_entry(3), archive_write_set_options(3), libarchive(3), <a href="/docs/linux/man/5-cpio/">cpio</a>(5), <a href="/docs/linux/man/5-mtree/">mtree</a>(5), <a href="/docs/linux/man/5-tar/">tar</a>(5)</p>
