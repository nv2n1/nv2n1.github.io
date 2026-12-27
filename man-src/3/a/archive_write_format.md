---
title: "archive_write_format(3)"
name: "archive_write_format"
section: "3"
letter: "a"
url: "/docs/linux/man/3-archive_write_format/"
description: "archive_write_set_format, archive_write_set_format_7zip, archive_write_set_format_ar, archive_write_set_format_ar_bsd, archive_write_set_format_ar_svr4, archive_write_set_format_by_name, archive_write_set_format_cpio, archive_write_set_format_cpio_bin, archive_write_set_format_cpio_newc, archive_write_set_format_cpio_odc, archive_write_set_format_cpio_pwb, archive_write_set_format_filter_by_ext, archive_write_set_format_filter_by_ext_def, archive_write_set_format_gnutar, archive_write_set_format_iso9660, archive_write_set_format_mtree, archive_write_set_format_mtree_classic, archive_write_set_format_mtree_default, archive_write_set_format_pax, archive_write_set_format_pax_restricted, archive_write_set_format_raw, archive_write_set_format_shar, archive_write_set_format_shar_dump, archive_write_set_format_ustar, archive_write_set_format_v7tar, archive_write_set_format_warc, archive_write_set_format_xar, archive_write_set_format_zip – functions for creating archives"
---

<p><code>archive_write_set_format</code>, <code>archive_write_set_format_7zip</code>, <code>archive_write_set_format_ar</code>, <code>archive_write_set_format_ar_bsd</code>, <code>archive_write_set_format_ar_svr4</code>, <code>archive_write_set_format_by_name</code>, <code>archive_write_set_format_cpio</code>, <code>archive_write_set_format_cpio_bin</code>, <code>archive_write_set_format_cpio_newc</code>, <code>archive_write_set_format_cpio_odc</code>, <code>archive_write_set_format_cpio_pwb</code>, <code>archive_write_set_format_filter_by_ext</code>, <code>archive_write_set_format_filter_by_ext_def</code>, <code>archive_write_set_format_gnutar</code>, <code>archive_write_set_format_iso9660</code>, <code>archive_write_set_format_mtree</code>, <code>archive_write_set_format_mtree_classic</code>, <code>archive_write_set_format_mtree_default</code>, <code>archive_write_set_format_pax</code>, <code>archive_write_set_format_pax_restricted</code>, <code>archive_write_set_format_raw</code>, <code>archive_write_set_format_shar</code>, <code>archive_write_set_format_shar_dump</code>, <code>archive_write_set_format_ustar</code>, <code>archive_write_set_format_v7tar</code>, <code>archive_write_set_format_warc</code>, <code>archive_write_set_format_xar</code>, <code>archive_write_set_format_zip</code> – functions for creating archives</p> <h2>LIBRARY</h2>
<p>Streaming Archive Library (libarchive, -larchive)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;archive.h&gt;
int
archive_write_set_format(struct archive *, int code);
int
archive_write_set_format_7zip(struct archive *);
int
archive_write_set_format_ar(struct archive *);
int
archive_write_set_format_ar_bsd(struct archive *);
int
archive_write_set_format_ar_svr4(struct archive *);
int
archive_write_set_format_by_name(struct archive *, const char *name);
int
archive_write_set_format_cpio(struct archive *);
int
archive_write_set_format_cpio_bin(struct archive *);
int
archive_write_set_format_cpio_newc(struct archive *);
int
archive_write_set_format_cpio_odc(struct archive *);
int
archive_write_set_format_cpio_pwb(struct archive *);
int
archive_write_set_format_filter_by_ext(struct archive *, const char *filename);
int
archive_write_set_format_filter_by_ext_def(struct archive *, const char *filename, const char *def_ext);
int
archive_write_set_format_gnutar(struct archive *);
int
archive_write_set_format_iso9660(struct archive *);
int
archive_write_set_format_mtree(struct archive *);
int
archive_write_set_format_pax(struct archive *);
int
archive_write_set_format_pax_restricted(struct archive *);
int
archive_write_set_format_raw(struct archive *);
int
archive_write_set_format_shar(struct archive *);
int
archive_write_set_format_shar_dump(struct archive *);
int
archive_write_set_format_ustar(struct archive *);
int
archive_write_set_format_v7tar(struct archive *);
int
archive_write_set_format_warc(struct archive *);
int
archive_write_set_format_xar(struct archive *);
int
archive_write_set_format_zip(struct archive *);</code></pre><h2>DESCRIPTION</h2>
<p>These functions set the format that will be used for the archive.</p>
<p>The library can write a variety of common archive formats.</p>
<dl> 
<dt><code>archive_write_set_format</code>()</dt> 
<dd>Sets the format based on the format code (see archive.h for the full list of format codes). In particular, this can be used in conjunction with <code>archive_format</code>() to create a new archive with the same format as an existing archive.</dd> 
<dt><code>archive_write_set_format_by_name</code>()</dt> 
<dd>Sets the corresponding format based on the common name.</dd> 
<dt><code>archive_write_set_format_filter_by_ext</code>() <code>archive_write_set_format_filter_by_ext_def</code>()</dt> 
<dd>Sets both filters and format based on the output filename, optionally referring to a default extension if the supplied filename does not have a known one. Supported extensions: .7z, .zip, .jar, .cpio, .iso, .a, .ar, .tar, .tgz, .tar.gz, .tar.bz2, .tar.xz</dd> 
<dt><code>archive_write_set_format_7zip</code>() <code>archive_write_set_format_ar_bsd</code>() <code>archive_write_set_format_ar_svr4</code>() <code>archive_write_set_format_cpio</code>() <code>archive_write_set_format_cpio_bin</code>() <code>archive_write_set_format_cpio_newc</code>() <code>archive_write_set_format_cpio_odc</code>() <code>archive_write_set_format_cpio_pwb</code>() <code>archive_write_set_format_gnutar</code>() <code>archive_write_set_format_iso9660</code>() <code>archive_write_set_format_mtree</code>() <code>archive_write_set_format_mtree_classic</code>() <code>archive_write_set_format_pax</code>() <code>archive_write_set_format_pax_restricted</code>() <code>archive_write_set_format_raw</code>() <code>archive_write_set_format_shar</code>() <code>archive_write_set_format_shar_dump</code>() <code>archive_write_set_format_ustar</code>() <code>archive_write_set_format_v7tar</code>() <code>archive_write_set_format_warc</code>() <code>archive_write_set_format_xar</code>() <code>archive_write_set_format_zip</code>()</dt> 
<dd>Set the format as specified. More details on the formats supported by libarchive can be found in the <a href="/docs/linux/man/5-libarchive-formats/">libarchive-formats</a>(5) manual page.</dd>
</dl> <h2>RETURN VALUES</h2>
<p>These functions return <code>ARCHIVE_OK</code> on success, or <code>ARCHIVE_FATAL</code>.</p> <h2>ERRORS</h2>
<p>Detailed error codes and textual descriptions are available from the <code>archive_errno</code>() and <code>archive_error_string</code>() functions.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-tar/">tar</a>(1), archive_write(3), archive_write_set_options(3), libarchive(3), <a href="/docs/linux/man/5-cpio/">cpio</a>(5), <a href="/docs/linux/man/5-libarchive-formats/">libarchive-formats</a>(5), <a href="/docs/linux/man/5-mtree/">mtree</a>(5), <a href="/docs/linux/man/5-tar/">tar</a>(5)</p>
