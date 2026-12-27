---
title: "archive_read_set_options(3)"
name: "archive_read_set_options"
section: "3"
letter: "a"
url: "/docs/linux/man/3-archive_read_set_options/"
description: "archive_read_set_filter_option, archive_read_set_format_option, archive_read_set_option, archive_read_set_options – functions controlling options for reading archives"
---

<p><code>archive_read_set_filter_option</code>, <code>archive_read_set_format_option</code>, <code>archive_read_set_option</code>, <code>archive_read_set_options</code> – functions controlling options for reading archives</p> <h2>LIBRARY</h2>
<p>Streaming Archive Library (libarchive, -larchive)</p> <h2>SYNOPSIS</h2>
<pre><code>int
archive_read_set_filter_option(struct archive *, const char *module, const char *option, const char *value);
int
archive_read_set_format_option(struct archive *, const char *module, const char *option, const char *value);
int
archive_read_set_option(struct archive *, const char *module, const char *option, const char *value);
int
archive_read_set_options(struct archive *, const char *options);</code></pre><h2>DESCRIPTION</h2>
<p>These functions provide a way for libarchive clients to configure specific read modules.</p>
<dl> 
<dt><code>archive_read_set_filter_option</code>(), <code>archive_read_set_format_option</code>()</dt> 
<dd>Specifies an option that will be passed to currently-registered filters (including decompression filters) or format readers. <p>If <var>option</var> and <var>value</var> are both <code>NULL</code>, these functions will do nothing and <code>ARCHIVE_OK</code> will be returned. If <var>option</var> is <code>NULL</code> but <var>value</var> is not, these functions will do nothing and <code>ARCHIVE_FAILED</code> will be returned.</p> <p>If <var>module</var> is not <code>NULL</code>, <var>option</var> and <var>value</var> will be provided to the filter or reader named <var>module</var>. The return value will be that of the module. If there is no such module, <code>ARCHIVE_FAILED</code> will be returned.</p> <p>If <var>module</var> is <code>NULL</code>, <var>option</var> and <var>value</var> will be provided to every registered module. If any module returns <code>ARCHIVE_FATAL</code>, this value will be returned immediately. Otherwise, <code>ARCHIVE_OK</code> will be returned if any module accepts the option, and <code>ARCHIVE_FAILED</code> in all other cases.</p> </dd> 
<dt><code>archive_read_set_option</code>()</dt> 
<dd>Calls <code>archive_read_set_format_option</code>(), then <code>archive_read_set_filter_option</code>(). If either function returns <code>ARCHIVE_FATAL</code>, <code>ARCHIVE_FATAL</code> will be returned immediately. Otherwise, greater of the two values will be returned.</dd> 
<dt><code>archive_read_set_options</code>()</dt> 
<dd><var>options</var> is a comma-separated list of options. If <var>options</var> is <code>NULL</code> or empty, <code>ARCHIVE_OK</code> will be returned immediately. <p>Calls <code>archive_read_set_option</code>() with each option in turn. If any <code>archive_read_set_option</code>() call returns <code>ARCHIVE_FATAL</code>, <code>ARCHIVE_FATAL</code> will be returned immediately.</p> <p>Individual options have one of the following forms:</p> <dl> 
<dt><var>option=value</var></dt> 
<dd>The option/value pair will be provided to every module. Modules that do not accept an option with this name will ignore it.</dd> 
<dt><var>option</var></dt> 
<dd>The option will be provided to every module with a value of “1”.</dd> 
<dt><var>!option</var></dt> 
<dd>The option will be provided to every module with a NULL value.</dd> 
<dt><var>module:option=value</var>, <var>module:option</var>, <var>module:!option</var></dt> 
<dd>As above, but the corresponding option and value will be provided only to modules whose name matches <var>module</var>.</dd> </dl> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>Format cab</dt> 
<dd> <dl> 
<dt><code>hdrcharset</code></dt> 
<dd>The value is used as a character set name that will be used when translating file names.</dd> </dl> </dd> 
<dt>Format cpio</dt> 
<dd> <dl> 
<dt><code>compat-2x</code></dt> 
<dd>Libarchive 2.x incorrectly encoded Unicode filenames on some platforms. This option mimics the libarchive 2.x filename handling so that such archives can be read correctly.</dd> 
<dt><code>hdrcharset</code></dt> 
<dd>The value is used as a character set name that will be used when translating file names.</dd> 
<dt><code>pwb</code></dt> 
<dd>When reading a binary CPIO archive, assume that it is in the original PWB cpio format, and handle file mode bits accordingly. The default is to assume v7 format.</dd> </dl> </dd> 
<dt>Format iso9660</dt> 
<dd> <dl> 
<dt><code>joliet</code></dt> 
<dd>Support Joliet extensions. Defaults to enabled, use <code>!joliet</code> to disable.</dd> 
<dt><code>rockridge</code></dt> 
<dd>Support RockRidge extensions. Defaults to enabled, use <code>!rockridge</code> to disable.</dd> </dl> </dd> 
<dt>Format lha</dt> 
<dd> <dl> 
<dt><code>hdrcharset</code></dt> 
<dd>The value is used as a character set name that will be used when translating file names.</dd> </dl> </dd> 
<dt>Format mtree</dt> 
<dd> <dl> 
<dt><code>checkfs</code></dt> 
<dd>Allow reading information missing from the mtree from the file system. Disabled by default.</dd> </dl> </dd> 
<dt>Format rar</dt> 
<dd> <dl> 
<dt><code>hdrcharset</code></dt> 
<dd>The value is used as a character set name that will be used when translating file names.</dd> </dl> </dd> 
<dt>Format tar</dt> 
<dd> <dl> 
<dt><code>compat-2x</code></dt> 
<dd>Libarchive 2.x incorrectly encoded Unicode filenames on some platforms. This option mimics the libarchive 2.x filename handling so that such archives can be read correctly.</dd> 
<dt><code>hdrcharset</code></dt> 
<dd>The value is used as a character set name that will be used when translating file names.</dd> 
<dt><code>mac-ext</code></dt> 
<dd>Support Mac OS metadata extension that records data in special files beginning with a period and underscore. Defaults to enabled on Mac OS, disabled on other platforms. Use <code>!mac-ext</code> to disable.</dd> 
<dt><code>read_concatenated_archives</code></dt> 
<dd>Ignore zeroed blocks in the archive, which occurs when multiple tar archives have been concatenated together. Without this option, only the contents of the first concatenated archive would be read.</dd> </dl> </dd> 
<dt>Format zip</dt> 
<dd> <dl> 
<dt><code>compat-2x</code></dt> 
<dd>Libarchive 2.x incorrectly encoded Unicode filenames on some platforms. This option mimics the libarchive 2.x filename handling so that such archives can be read correctly.</dd> 
<dt><code>hdrcharset</code></dt> 
<dd>The value is used as a character set name that will be used when translating file names.</dd> 
<dt><code>ignorecrc32</code></dt> 
<dd>Skip the CRC32 check. Mostly used for testing.</dd> 
<dt><code>mac-ext</code></dt> 
<dd>Support Mac OS metadata extension that records data in special files beginning with a period and underscore. Defaults to enabled on Mac OS, disabled on other platforms. Use <code>!mac-ext</code> to disable.</dd> </dl> </dd>
</dl> <h2>ERRORS</h2>
<p>Detailed error codes and textual descriptions are available from the <code>archive_errno</code>() and <code>archive_error_string</code>() functions.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-tar/">tar</a>(1), archive_read(3), archive_write_set_options(3), libarchive(3)</p>
