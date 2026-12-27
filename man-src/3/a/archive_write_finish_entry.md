---
title: "archive_write_finish_entry(3)"
name: "archive_write_finish_entry"
section: "3"
letter: "a"
url: "/docs/linux/man/3-archive_write_finish_entry/"
description: "archive_write_finish_entry – functions for creating archives"
---

<p><code>archive_write_finish_entry</code> – functions for creating archives</p> <h2>LIBRARY</h2>
<p>Streaming Archive Library (libarchive, -larchive)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;archive.h&gt;
int
archive_write_finish_entry(struct archive *);</code></pre><h2>DESCRIPTION</h2>
<p>Close out the entry just written. In particular, this writes out the final padding required by some formats. Ordinarily, clients never need to call this, as it is called automatically by <code>archive_write_header</code>() and <code>archive_write_close</code>() as needed. For archive_write_disk handles, this flushes pending file attribute changes like modification time.</p> <h2>RETURN VALUES</h2>
<p>This function returns <code>ARCHIVE_OK</code> on success, or one of several non-zero error codes for errors. Specific error codes include: <code>ARCHIVE_RETRY</code> for operations that might succeed if retried, <code>ARCHIVE_WARN</code> for unusual conditions that do not prevent further operations, and <code>ARCHIVE_FATAL</code> for serious errors that make remaining operations impossible.</p> <h2>ERRORS</h2>
<p>Detailed error codes and textual descriptions are available from the <code>archive_errno</code>() and <code>archive_error_string</code>() functions.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-tar/">tar</a>(1), archive_write_data(3), archive_write_set_options(3), libarchive(3), <a href="/docs/linux/man/5-cpio/">cpio</a>(5), <a href="/docs/linux/man/5-mtree/">mtree</a>(5), <a href="/docs/linux/man/5-tar/">tar</a>(5)</p>
