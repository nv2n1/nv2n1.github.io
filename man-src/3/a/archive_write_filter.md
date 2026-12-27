---
title: "archive_write_filter(3)"
name: "archive_write_filter"
section: "3"
letter: "a"
url: "/docs/linux/man/3-archive_write_filter/"
description: "archive_write_add_filter_b64encode, archive_write_add_filter_by_name, archive_write_add_filter_bzip2, archive_write_add_filter_compress, archive_write_add_filter_grzip, archive_write_add_filter_gzip, archive_write_add_filter_lrzip, archive_write_add_filter_lz4, archive_write_add_filter_lzip, archive_write_add_filter_lzma, archive_write_add_filter_lzop, archive_write_add_filter_none, archive_write_add_filter_program, archive_write_add_filter_uuencode, archive_write_add_filter_xz, archive_write_add_filter_zstd – functions enabling output filters"
---

<p><code>archive_write_add_filter_b64encode</code>, <code>archive_write_add_filter_by_name</code>, <code>archive_write_add_filter_bzip2</code>, <code>archive_write_add_filter_compress</code>, <code>archive_write_add_filter_grzip</code>, <code>archive_write_add_filter_gzip</code>, <code>archive_write_add_filter_lrzip</code>, <code>archive_write_add_filter_lz4</code>, <code>archive_write_add_filter_lzip</code>, <code>archive_write_add_filter_lzma</code>, <code>archive_write_add_filter_lzop</code>, <code>archive_write_add_filter_none</code>, <code>archive_write_add_filter_program</code>, <code>archive_write_add_filter_uuencode</code>, <code>archive_write_add_filter_xz</code>, <code>archive_write_add_filter_zstd</code> – functions enabling output filters</p> <h2>LIBRARY</h2>
<p>Streaming Archive Library (libarchive, -larchive)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;archive.h&gt;
int
archive_write_add_filter_b64encode(struct archive *);
int
archive_write_add_filter_by_name(struct archive *, const char *name);
int
archive_write_add_filter_bzip2(struct archive *);
int
archive_write_add_filter_compress(struct archive *);
int
archive_write_add_filter_grzip(struct archive *);
int
archive_write_add_filter_gzip(struct archive *);
int
archive_write_add_filter_lrzip(struct archive *);
int
archive_write_add_filter_lz4(struct archive *);
int
archive_write_add_filter_lzip(struct archive *);
int
archive_write_add_filter_lzma(struct archive *);
int
archive_write_add_filter_lzop(struct archive *);
int
archive_write_add_filter_none(struct archive *);
int
archive_write_add_filter_program(struct archive *, const char * cmd);
int
archive_write_add_filter_uuencode(struct archive *);
int
archive_write_add_filter_xz(struct archive *);
int
archive_write_add_filter_zstd(struct archive *);</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><code>archive_write_add_filter_bzip2</code>(), <code>archive_write_add_filter_compress</code>(), <code>archive_write_add_filter_grzip</code>(), <code>archive_write_add_filter_gzip</code>(), <code>archive_write_add_filter_lrzip</code>(), <code>archive_write_add_filter_lz4</code>(), <code>archive_write_add_filter_lzip</code>(), <code>archive_write_add_filter_lzma</code>(), <code>archive_write_add_filter_lzop</code>(), <code>archive_write_add_filter_xz</code>(), <code>archive_write_add_filter_zstd</code>(),</dt> 
<dd>The resulting archive will be compressed as specified. Note that the compressed output is always properly blocked.</dd> 
<dt><code>archive_write_add_filter_b64encode</code>(), <code>archive_write_add_filter_uuencode</code>(),</dt> 
<dd>The output will be encoded as specified. The encoded output is always properly blocked.</dd> 
<dt><code>archive_write_add_filter_by_name</code>()</dt> 
<dd>Sets the corresponding filter based on the common name.</dd> 
<dt><code>archive_write_add_filter_none</code>()</dt> 
<dd>This is never necessary. It is provided only for backwards compatibility.</dd> 
<dt><code>archive_write_add_filter_program</code>()</dt> 
<dd>The archive will be fed into the specified compression program. The output of that program is blocked and written to the client write callbacks.</dd>
</dl> <h2>RETURN VALUES</h2>
<p>These functions return <code>ARCHIVE_OK</code> (or <code>ARCHIVE_WARN</code> if an external program had to be executed to handle the filter) on success, or <code>ARCHIVE_FATAL</code>.</p> <h2>ERRORS</h2>
<p>Detailed error codes and textual descriptions are available from the <code>archive_errno</code>() and <code>archive_error_string</code>() functions.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-tar/">tar</a>(1), archive_write(3), archive_write_format(3), archive_write_set_options(3), libarchive(3), <a href="/docs/linux/man/5-cpio/">cpio</a>(5), <a href="/docs/linux/man/5-mtree/">mtree</a>(5), <a href="/docs/linux/man/5-tar/">tar</a>(5)</p>
