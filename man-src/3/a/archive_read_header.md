---
title: "archive_read_header(3)"
name: "archive_read_header"
section: "3"
letter: "a"
url: "/docs/linux/man/3-archive_read_header/"
description: "archive_read_next_header, archive_read_next_header2 – functions for reading streaming archives"
---

<p><code>archive_read_next_header</code>, <code>archive_read_next_header2</code> – functions for reading streaming archives</p> <h2>LIBRARY</h2>
<p>Streaming Archive Library (libarchive, -larchive)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;archive.h&gt;
int
archive_read_next_header(struct archive *, struct archive_entry **);
int
archive_read_next_header2(struct archive *, struct archive_entry *);</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><code>archive_read_next_header</code>()</dt> 
<dd>Read the header for the next entry and return a pointer to a struct archive_entry. This is a convenience wrapper around <code>archive_read_next_header2</code>() that reuses an internal struct archive_entry object for each request.</dd> 
<dt><code>archive_read_next_header2</code>()</dt> 
<dd>Read the header for the next entry and populate the provided struct archive_entry.</dd>
</dl> <h2>RETURN VALUES</h2>
<p>These functions return <code>ARCHIVE_OK</code> (the operation succeeded), <code>ARCHIVE_WARN</code> (the operation succeeded but a non-critical error was encountered), <code>ARCHIVE_EOF</code> (end-of-archive was encountered), <code>ARCHIVE_RETRY</code> (the operation failed but can be retried), and <code>ARCHIVE_FATAL</code> (there was a fatal error; the archive should be closed immediately).</p> <h2>ERRORS</h2>
<p>Detailed error codes and textual descriptions are available from the <code>archive_errno</code>() and <code>archive_error_string</code>() functions.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-tar/">tar</a>(1), archive_read(3), archive_read_data(3), archive_read_extract(3), archive_read_filter(3), archive_read_format(3), archive_read_open(3), archive_read_set_options(3), archive_util(3), libarchive(3), <a href="/docs/linux/man/5-tar/">tar</a>(5)</p>
