---
title: "archive_read_filter(3)"
name: "archive_read_filter"
section: "3"
letter: "a"
url: "/docs/linux/man/3-archive_read_filter/"
description: "archive_read_support_filter_all, archive_read_support_filter_bzip2, archive_read_support_filter_compress, archive_read_support_filter_gzip, archive_read_support_filter_lz4, archive_read_support_filter_lzma, archive_read_support_filter_none, archive_read_support_filter_rpm, archive_read_support_filter_uu, archive_read_support_filter_xz, archive_read_support_filter_zstd, archive_read_support_filter_program, archive_read_support_filter_program_signature – functions for reading streaming archives"
---

<p><code>archive_read_support_filter_all</code>, <code>archive_read_support_filter_bzip2</code>, <code>archive_read_support_filter_compress</code>, <code>archive_read_support_filter_gzip</code>, <code>archive_read_support_filter_lz4</code>, <code>archive_read_support_filter_lzma</code>, <code>archive_read_support_filter_none</code>, <code>archive_read_support_filter_rpm</code>, <code>archive_read_support_filter_uu</code>, <code>archive_read_support_filter_xz</code>, <code>archive_read_support_filter_zstd</code>, <code>archive_read_support_filter_program</code>, <code>archive_read_support_filter_program_signature</code> – functions for reading streaming archives</p> <h2>LIBRARY</h2>
<p>Streaming Archive Library (libarchive, -larchive)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;archive.h&gt;
int
archive_read_support_filter_all(struct archive *);
int
archive_read_support_filter_by_code(struct archive *, int);
int
archive_read_support_filter_bzip2(struct archive *);
int
archive_read_support_filter_compress(struct archive *);
int
archive_read_support_filter_grzip(struct archive *);
int
archive_read_support_filter_gzip(struct archive *);
int
archive_read_support_filter_lrzip(struct archive *);
int
archive_read_support_filter_lz4(struct archive *);
int
archive_read_support_filter_lzma(struct archive *);
int
archive_read_support_filter_lzop(struct archive *);
int
archive_read_support_filter_none(struct archive *);
int
archive_read_support_filter_rpm(struct archive *);
int
archive_read_support_filter_uu(struct archive *);
int
archive_read_support_filter_xz(struct archive *);
int
archive_read_support_filter_zstd(struct archive *);
int
archive_read_support_filter_program(struct archive *, const char *cmd);
int
archive_read_support_filter_program_signature(struct archive *, const char *cmd, const void *signature, size_t signature_length);</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><code>archive_read_support_filter_bzip2</code>(), <code>archive_read_support_filter_compress</code>(), <code>archive_read_support_filter_grzip</code>(), <code>archive_read_support_filter_gzip</code>(), <code>archive_read_support_filter_lrzip</code>(), <code>archive_read_support_filter_lz4</code>(), <code>archive_read_support_filter_lzma</code>(), <code>archive_read_support_filter_lzop</code>(), <code>archive_read_support_filter_none</code>(), <code>archive_read_support_filter_rpm</code>(), <code>archive_read_support_filter_uu</code>(), <code>archive_read_support_filter_xz</code>(), <code>archive_read_support_filter_zstd</code>(),</dt> 
<dd>Enables auto-detection code and decompression support for the specified compression. These functions may fall back on external programs if an appropriate library was not available at build time. Decompression using an external program is usually slower than decompression through built-in libraries. Note that “none” is always enabled by default.</dd> 
<dt><code>archive_read_support_filter_all</code>()</dt> 
<dd>Enables all available decompression filters.</dd> 
<dt><code>archive_read_support_filter_by_code</code>()</dt> 
<dd>Enables a single filter specified by the filter code. This function does not work with <code>ARCHIVE_FILTER_PROGRAM</code>. Note: In statically-linked executables, this will cause your program to include support for every filter. If executable size is a concern, you may wish to avoid using this function.</dd> 
<dt><code>archive_read_support_filter_program</code>()</dt> 
<dd>Data is fed through the specified external program before being dearchived. Note that this disables automatic detection of the compression format, so it makes no sense to specify this in conjunction with any other decompression option.</dd> 
<dt><code>archive_read_support_filter_program_signature</code>()</dt> 
<dd>This feeds data through the specified external program but only if the initial bytes of the data match the specified signature value.</dd>
</dl> <h2>RETURN VALUES</h2>
<p>These functions return <code>ARCHIVE_OK</code> if the compression is fully supported, <code>ARCHIVE_WARN</code> if the compression is supported only through an external program, or <code>ARCHIVE_FATAL</code> on error.</p>
<p><code>archive_read_support_filter_none</code>() always succeeds.</p> <h2>ERRORS</h2>
<p>Detailed error codes and textual descriptions are available from the <code>archive_errno</code>() and <code>archive_error_string</code>() functions.</p> <h2>SEE ALSO</h2>
<p>archive_read(3), archive_read_data(3), archive_read_format(3), libarchive(3)</p>
