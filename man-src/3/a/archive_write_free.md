---
title: "archive_write_free(3)"
name: "archive_write_free"
section: "3"
letter: "a"
url: "/docs/linux/man/3-archive_write_free/"
description: "archive_write_fail, archive_write_close, archive_write_finish, archive_write_free – functions for creating archives"
---

<p><code>archive_write_fail</code>, <code>archive_write_close</code>, <code>archive_write_finish</code>, <code>archive_write_free</code> – functions for creating archives</p> <h2>LIBRARY</h2>
<p>Streaming Archive Library (libarchive, -larchive)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;archive.h&gt;
int
archive_write_fail(struct archive *);
int
archive_write_close(struct archive *);
int
archive_write_finish(struct archive *);
int
archive_write_free(struct archive *);</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><code>archive_write_fail</code>()</dt> 
<dd>Always returns <code>ARCHIVE_FATAL</code>. This marks the archive object as being unusable; after calling this function, the only call that can succeed is <code>archive_write_free</code>() to release the resources. This can be used to speed recovery when the archive creation must be aborted. Note that the created archive is likely to be malformed in this case;</dd> 
<dt><code>archive_write_close</code>()</dt> 
<dd>Complete the archive and invoke the close callback.</dd> 
<dt><code>archive_write_finish</code>()</dt> 
<dd>This is a deprecated synonym for <code>archive_write_free</code>().</dd> 
<dt><code>archive_write_free</code>()</dt> 
<dd>Invokes <code>archive_write_close</code>() if necessary, then releases all resources. If you need detailed information about <code>archive_write_close</code>() failures, you should be careful to call it separately, as you cannot obtain error information after <code>archive_write_free</code>() returns.</dd>
</dl> <h2>RETURN VALUES</h2>
<p>These functions return <code>ARCHIVE_OK</code> on success, or <code>ARCHIVE_FATAL</code>.</p> <h2>ERRORS</h2>
<p>Detailed error codes and textual descriptions are available from the <code>archive_errno</code>() and <code>archive_error_string</code>() functions.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-tar/">tar</a>(1), archive_write_set_options(3), libarchive(3), <a href="/docs/linux/man/5-cpio/">cpio</a>(5), <a href="/docs/linux/man/5-mtree/">mtree</a>(5), <a href="/docs/linux/man/5-tar/">tar</a>(5)</p>
