---
title: "archive_read_extract(3)"
name: "archive_read_extract"
section: "3"
letter: "a"
url: "/docs/linux/man/3-archive_read_extract/"
description: "archive_read_extract, archive_read_extract2, archive_read_extract_set_progress_callback – functions for reading streaming archives"
---

<p><code>archive_read_extract</code>, <code>archive_read_extract2</code>, <code>archive_read_extract_set_progress_callback</code> – functions for reading streaming archives</p> <h2>LIBRARY</h2>
<p>Streaming Archive Library (libarchive, -larchive)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;archive.h&gt;
int
archive_read_extract(struct archive *, struct archive_entry *, int flags);
int
archive_read_extract2(struct archive *src, struct archive_entry *, struct archive *dest);
void
archive_read_extract_set_progress_callback(struct archive *, void (*func)(void *), void *user_data);</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><code>archive_read_extract</code>(), <code>archive_read_extract_set_skip_file</code>()</dt> 
<dd>A convenience function that wraps the corresponding archive_write_disk(3) interfaces. The first call to <code>archive_read_extract</code>() creates a restore object using archive_write_disk_new(3) and archive_write_disk_set_standard_lookup(3), then transparently invokes archive_write_disk_set_options(3), archive_write_header(3), archive_write_data(3), and archive_write_finish_entry(3) to create the entry on disk and copy data into it. The <var>flags</var> argument is passed unmodified to archive_write_disk_set_options(3).</dd> 
<dt><code>archive_read_extract2</code>()</dt> 
<dd>This is another version of <code>archive_read_extract</code>() that allows you to provide your own restore object. In particular, this allows you to override the standard lookup functions using archive_write_disk_set_group_lookup(3), and archive_write_disk_set_user_lookup(3). Note that <code>archive_read_extract2</code>() does not accept a <var>flags</var> argument; you should use <code>archive_write_disk_set_options</code>() to set the restore options yourself.</dd> 
<dt><code>archive_read_extract_set_progress_callback</code>()</dt> 
<dd>Sets a pointer to a user-defined callback that can be used for updating progress displays during extraction. The progress function will be invoked during the extraction of large regular files. The progress function will be invoked with the pointer provided to this call. Generally, the data pointed to should include a reference to the archive object and the archive_entry object so that various statistics can be retrieved for the progress display.</dd>
</dl> <h2>RETURN VALUES</h2>
<p>Most functions return zero on success, non-zero on error. The possible return codes include: <code>ARCHIVE_OK</code> (the operation succeeded), <code>ARCHIVE_WARN</code> (the operation succeeded but a non-critical error was encountered), <code>ARCHIVE_EOF</code> (end-of-archive was encountered), <code>ARCHIVE_RETRY</code> (the operation failed but can be retried), and <code>ARCHIVE_FATAL</code> (there was a fatal error; the archive should be closed immediately).</p> <h2>ERRORS</h2>
<p>Detailed error codes and textual descriptions are available from the <code>archive_errno</code>() and <code>archive_error_string</code>() functions.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-tar/">tar</a>(1), archive_read(3), archive_read_data(3), archive_read_filter(3), archive_read_format(3), archive_read_open(3), archive_read_set_options(3), archive_util(3), libarchive(3), <a href="/docs/linux/man/5-tar/">tar</a>(5)</p>
