---
title: "archive_util(3)"
name: "archive_util"
section: "3"
letter: "a"
url: "/docs/linux/man/3-archive_util/"
description: "archive_clear_error, archive_compression, archive_compression_name, archive_copy_error, archive_errno, archive_error_string, archive_file_count, archive_filter_bytes, archive_filter_code, archive_filter_count, archive_filter_name, archive_format, archive_format_name, archive_free, archive_position_compressed, archive_position_uncompressed, archive_set_error – libarchive utility functions"
---

<p><code>archive_clear_error</code>, <code>archive_compression</code>, <code>archive_compression_name</code>, <code>archive_copy_error</code>, <code>archive_errno</code>, <code>archive_error_string</code>, <code>archive_file_count</code>, <code>archive_filter_bytes</code>, <code>archive_filter_code</code>, <code>archive_filter_count</code>, <code>archive_filter_name</code>, <code>archive_format</code>, <code>archive_format_name</code>, <code>archive_free</code>, <code>archive_position_compressed</code>, <code>archive_position_uncompressed</code>, <code>archive_set_error</code> – libarchive utility functions</p> <h2>LIBRARY</h2>
<p>Streaming Archive Library (libarchive, -larchive)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;archive.h&gt;
void
archive_clear_error(struct archive *);
int
archive_compression(struct archive *);
const char *
archive_compression_name(struct archive *);
void
archive_copy_error(struct archive *, struct archive *);
int
archive_errno(struct archive *);
const char *
archive_error_string(struct archive *);
int
archive_file_count(struct archive *);
int64_t
archive_filter_bytes(struct archive *, int);
int
archive_filter_code(struct archive *, int);
int
archive_filter_count(struct archive *, int);
const char *
archive_filter_name(struct archive *, int);
int
archive_format(struct archive *);
const char *
archive_format_name(struct archive *);
int
archive_free(struct archive *);
int64_t
archive_position_compressed(struct archive *);
int64_t
archive_position_uncompressed(struct archive *);
void
archive_set_error(struct archive *, int error_code, const char *fmt, ...);</code></pre><h2>DESCRIPTION</h2>
<p>These functions provide access to various information about the struct archive object used in the libarchive(3) library.</p>
<dl> 
<dt><code>archive_clear_error</code>()</dt> 
<dd>Clears any error information left over from a previous call. Not generally used in client code.</dd> 
<dt><code>archive_compression</code>()</dt> 
<dd>Synonym for <code>archive_filter_code</code>(<var>a</var>, <var>0</var>).</dd> 
<dt><code>archive_compression_name</code>()</dt> 
<dd>Synonym for <code>archive_filter_name</code>(<var>a</var>, <var>0</var>).</dd> 
<dt><code>archive_copy_error</code>()</dt> 
<dd>Copies error information from one archive to another.</dd> 
<dt><code>archive_errno</code>()</dt> 
<dd>Returns a numeric error code (see errno(2)) indicating the reason for the most recent error return. Note that this can not be reliably used to detect whether an error has occurred. It should be used only after another libarchive function has returned an error status.</dd> 
<dt><code>archive_error_string</code>()</dt> 
<dd>Returns a textual error message suitable for display. The error message here is usually more specific than that obtained from passing the result of <code>archive_errno</code>() to <a href="/docs/linux/man/3-strerror/">strerror</a>(3).</dd> 
<dt><code>archive_file_count</code>()</dt> 
<dd>Returns a count of the number of files processed by this archive object. The count is incremented by calls to archive_write_header(3) or archive_read_next_header(3).</dd> 
<dt><code>archive_filter_code</code>()</dt> 
<dd>Returns a numeric code identifying the indicated filter. See <code>archive_filter_count</code>() for details of the numbering.</dd> 
<dt><code>archive_filter_count</code>()</dt> 
<dd>Returns the number of filters in the current pipeline. For read archive handles, these filters are added automatically by the automatic format detection. For write archive handles, these filters are added by calls to the various <code>archive_write_add_filter_XXX</code>() functions. Filters in the resulting pipeline are numbered so that filter 0 is the filter closest to the format handler. As a convenience, functions that expect a filter number will accept -1 as a synonym for the highest-numbered filter. <p>For example, when reading a uuencoded gzipped tar archive, there are three filters: filter 0 is the gunzip filter, filter 1 is the uudecode filter, and filter 2 is the pseudo-filter that wraps the archive read functions. In this case, requesting <code>archive_filter_bytes</code>(<var>a</var>, <var>-1</var>) would be a synonym for <code>archive_filter_bytes</code>(<var>a</var>, <var>2</var>) which would return the number of bytes currently read from the archive, while <code>archive_filter_bytes</code>(<var>a</var>, <var>1</var>) would return the number of bytes after uudecoding, and <code>archive_filter_bytes</code>(<var>a</var>, <var>0</var>) would return the number of bytes after decompression.</p> </dd> 
<dt><code>archive_filter_name</code>()</dt> 
<dd>Returns a textual name identifying the indicated filter. See <code>archive_filter_count</code>() for details of the numbering.</dd> 
<dt><code>archive_format</code>()</dt> 
<dd>Returns a numeric code indicating the format of the current archive entry. This value is set by a successful call to <code>archive_read_next_header</code>(). Note that it is common for this value to change from entry to entry. For example, a tar archive might have several entries that utilize GNU tar extensions and several entries that do not. These entries will have different format codes.</dd> 
<dt><code>archive_format_name</code>()</dt> 
<dd>A textual description of the format of the current entry.</dd> 
<dt><code>archive_free</code>()</dt> 
<dd>Closes the archive if necessary, then releases all resources.</dd> 
<dt><code>archive_filter_bytes</code>()</dt> 
<dd>Returns the number of bytes read from or written to the indicated filter. In particular, <code>archive_filter_bytes</code>(<var>a</var>, <var>0</var>) returns the number of bytes read or written by the format handler, while <code>archive_filter_bytes</code>(<var>a</var>, <var>-1</var>) returns the number of bytes read or written to the archive. See <code>archive_filter_count</code>() for details of the numbering here.</dd> 
<dt><code>archive_position_compressed</code>()</dt> 
<dd>Synonym for <code>archive_filter_bytes</code>(<var>a</var>, <var>-1</var>).</dd> 
<dt><code>archive_position_uncompressed</code>()</dt> 
<dd>Synonym for <code>archive_filter_bytes</code>(<var>a</var>, <var>0</var>).</dd> 
<dt><code>archive_set_error</code>()</dt> 
<dd>Sets the numeric error code and error description that will be returned by <code>archive_errno</code>() and <code>archive_error_string</code>(). This function should be used within I/O callbacks to set system-specific error codes and error descriptions. This function accepts a printf-like format string and arguments. However, you should be careful to use only the following printf format specifiers: “%c”, “%d”, “%jd”, “%jo”, “%ju”, “%jx”, “%ld”, “%lo”, “%lu”, “%lx”, “%o”, “%u”, “%s”, “%x”, “%%”. Field-width specifiers and other printf features are not uniformly supported and should not be used.</dd>
</dl> <h2>SEE ALSO</h2>
<p>archive_read(3), archive_write(3), libarchive(3), <a href="/docs/linux/man/3-printf/">printf</a>(3)</p> <h2>HISTORY</h2>
<p>The <code>libarchive</code> library first appeared in FreeBSD 5.3.</p> <h2>AUTHORS</h2>
<p>The <code>libarchive</code> library was written by Tim Kientzle ⟨kientzle@acm.org⟩.</p>
