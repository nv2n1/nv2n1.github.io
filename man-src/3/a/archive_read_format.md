---
title: "archive_read_format(3)"
name: "archive_read_format"
section: "3"
letter: "a"
url: "/docs/linux/man/3-archive_read_format/"
description: "archive_read_support_format_7zip, archive_read_support_format_all, archive_read_support_format_ar, archive_read_support_format_by_code, archive_read_support_format_cab, archive_read_support_format_cpio, archive_read_support_format_empty, archive_read_support_format_iso9660, archive_read_support_format_lha, archive_read_support_format_mtree, archive_read_support_format_rar, archive_read_support_format_rar5, archive_read_support_format_raw, archive_read_support_format_tar, archive_read_support_format_warc, archive_read_support_format_xar, archive_read_support_format_zip – functions for reading streaming archives"
---

<p><code>archive_read_support_format_7zip</code>, <code>archive_read_support_format_all</code>, <code>archive_read_support_format_ar</code>, <code>archive_read_support_format_by_code</code>, <code>archive_read_support_format_cab</code>, <code>archive_read_support_format_cpio</code>, <code>archive_read_support_format_empty</code>, <code>archive_read_support_format_iso9660</code>, <code>archive_read_support_format_lha</code>, <code>archive_read_support_format_mtree</code>, <code>archive_read_support_format_rar</code>, <code>archive_read_support_format_rar5</code>, <code>archive_read_support_format_raw</code>, <code>archive_read_support_format_tar</code>, <code>archive_read_support_format_warc</code>, <code>archive_read_support_format_xar</code>, <code>archive_read_support_format_zip</code> – functions for reading streaming archives</p> <h2>LIBRARY</h2>
<p>Streaming Archive Library (libarchive, -larchive)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;archive.h&gt;
int
archive_read_support_format_7zip(struct archive *);
int
archive_read_support_format_all(struct archive *);
int
archive_read_support_format_ar(struct archive *);
int
archive_read_support_format_by_code(struct archive *, int);
int
archive_read_support_format_cab(struct archive *);
int
archive_read_support_format_cpio(struct archive *);
int
archive_read_support_format_empty(struct archive *);
int
archive_read_support_format_iso9660(struct archive *);
int
archive_read_support_format_lha(struct archive *);
int
archive_read_support_format_mtree(struct archive *);
int
archive_read_support_format_rar(struct archive *);
int
archive_read_support_format_rar5(struct archive *);
int
archive_read_support_format_raw(struct archive *);
int
archive_read_support_format_tar(struct archive *);
int
archive_read_support_format_warc(struct archive *);
int
archive_read_support_format_xar(struct archive *);
int
archive_read_support_format_zip(struct archive *);</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><code>archive_read_support_format_7zip</code>(), <code>archive_read_support_format_ar</code>(), <code>archive_read_support_format_cab</code>(), <code>archive_read_support_format_cpio</code>(), <code>archive_read_support_format_iso9660</code>(), <code>archive_read_support_format_lha</code>(), <code>archive_read_support_format_mtree</code>(), <code>archive_read_support_format_rar</code>(), <code>archive_read_support_format_rar5</code>(), <code>archive_read_support_format_raw</code>(), <code>archive_read_support_format_tar</code>(), <code>archive_read_support_format_warc</code>(), <code>archive_read_support_format_xar</code>(), <code>archive_read_support_format_zip</code>()</dt> 
<dd>Enables support---including auto-detection code---for the specified archive format. For example, <code>archive_read_support_format_tar</code>() enables support for a variety of standard tar formats, old-style tar, ustar, pax interchange format, and many common variants. <code>archive_read_support_format_zip</code>() enables support for both the streaming and the seeking zip readers, which can separately be enabled by respectively <code>archive_read_support_format_zip_streamable</code>() and <code>archive_read_support_format_zip_seekable</code>()</dd> 
<dt><code>archive_read_support_format_all</code>()</dt> 
<dd>Enables support for all available formats except the “raw” format (see below).</dd> 
<dt><code>archive_read_support_format_by_code</code>()</dt> 
<dd>Enables a single format specified by the format code. This can be useful when reading a single archive twice; use <code>archive_format</code>() after reading the first time and pass the resulting code to this function to selectively enable only the necessary format support. Note: In statically-linked executables, this will cause your program to include support for every format. If executable size is a concern, you may wish to avoid using this function.</dd> 
<dt><code>archive_read_support_format_empty</code>()</dt> 
<dd>Enables support for treating empty files as empty archives. Because empty files are valid for several different formats, it is not possible to accurately determine a format for an empty file based purely on contents. So empty files are treated by libarchive as a distinct format.</dd> 
<dt><code>archive_read_support_format_raw</code>()</dt> 
<dd>The “raw” format handler allows libarchive to be used to read arbitrary data. It treats any data stream as an archive with a single entry. The pathname of this entry is “data”; all other entry fields are unset. This is not enabled by <code>archive_read_support_format_all</code>() in order to avoid erroneous handling of damaged archives.</dd>
</dl> <h2>RETURN VALUES</h2>
<p>These functions return <code>ARCHIVE_OK</code> on success, or <code>ARCHIVE_FATAL</code>.</p> <h2>ERRORS</h2>
<p>Detailed error codes and textual descriptions are available from the <code>archive_errno</code>() and <code>archive_error_string</code>() functions.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-tar/">tar</a>(1), archive_read_data(3), archive_read_filter(3), archive_read_set_options(3), archive_util(3), libarchive(3), <a href="/docs/linux/man/5-tar/">tar</a>(5)</p> <h2>BUGS</h2>
<p>Many traditional archiver programs treat empty files as valid empty archives. For example, many implementations of <a href="/docs/linux/man/1-tar/">tar</a>(1) allow you to append entries to an empty file. Of course, it is impossible to determine the format of an empty file by inspecting the contents, so this library treats empty files as having a special “empty” format.</p>
<p>Using the “raw” handler together with any other handler will often work but can produce surprising results.</p>
