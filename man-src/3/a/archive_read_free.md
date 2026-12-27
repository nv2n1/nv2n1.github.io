---
title: "archive_read_free(3)"
name: "archive_read_free"
section: "3"
letter: "a"
url: "/docs/linux/man/3-archive_read_free/"
description: "archive_read_close, archive_read_finish, archive_read_free – functions for reading streaming archives"
---

<p><code>archive_read_close</code>, <code>archive_read_finish</code>, <code>archive_read_free</code> – functions for reading streaming archives</p> <h2>LIBRARY</h2>
<p>Streaming Archive Library (libarchive, -larchive)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;archive.h&gt;
int
archive_read_close(struct archive *);
int
archive_read_finish(struct archive *);
int
archive_read_free(struct archive *);</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><code>archive_read_close</code>()</dt> 
<dd>Complete the archive and invoke the close callback.</dd> 
<dt><code>archive_read_finish</code>()</dt> 
<dd>This is a deprecated synonym for <code>archive_read_free</code>(). The new name was introduced with libarchive 3.0. Applications that need to compile with either libarchive 2 or libarchive 3 should continue to use the <code>archive_read_finish</code>() name. Both names will be supported until libarchive 4.0 is released, which is not expected to occur earlier than 2013.</dd> 
<dt><code>archive_read_free</code>()</dt> 
<dd>Invokes <code>archive_read_close</code>() if it was not invoked manually, then release all resources. Note: In libarchive 1.x, this function was declared to return <var>void</var>, which made it impossible to detect certain errors when <code>archive_read_close</code>() was invoked implicitly from this function. The declaration is corrected beginning with libarchive 2.0.</dd>
</dl> <h2>RETURN VALUES</h2>
<p>These functions return <code>ARCHIVE_OK</code> on success, or <code>ARCHIVE_FATAL</code>.</p> <h2>ERRORS</h2>
<p>Detailed error codes and textual descriptions are available from the <code>archive_errno</code>() and <code>archive_error_string</code>() functions.</p> <h2>SEE ALSO</h2>
<p>archive_read_data(3), archive_read_filter(3), archive_read_format(3), archive_read_new(3), archive_read_open(3), archive_read_set_options(3), archive_util(3), libarchive(3)</p>
