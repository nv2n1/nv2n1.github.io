---
title: "zip_source_zip_file_create(3)"
name: "zip_source_zip_file_create"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_source_zip_file_create/"
description: "zip_source_zip_file, zip_source_zip_file_create – create data source from zip file"
---

<p><code>zip_source_zip_file</code>, <code>zip_source_zip_file_create</code> – create data source from zip file</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
zip_source_t *
zip_source_zip_file(zip_t *archive, zip_t *srcarchive, zip_uint64_t srcidx, zip_flags_t flags, zip_uint64_t start, zip_int64_t length, const char *password);
zip_source_t *
zip_source_zip_file_create(zip_t *srcarchive, zip_uint64_t srcidx, zip_flags_t flags, zip_uint64_t start, zip_int64_t length, const char *password, zip_error_t *error);</code></pre><h2>DESCRIPTION</h2>
<p>The functions <code>zip_source_zip_file</code>() and <code>zip_source_zip_file_create</code>() create a zip source from a file in a zip archive. The <var>srcarchive</var> argument is the (open) zip archive containing the source zip file at index <var>srcidx</var>. <var>length</var> bytes from offset <var>start</var> will be used in the zip_source. If <var>length</var> is -1, the rest of the file, starting from <var>start</var>, is used.</p>
<p>If you intend to copy a file from one archive to another, using the flag <code>ZIP_FL_COMPRESSED</code> is more efficient, as it avoids recompressing the file data.</p>
<p>Supported flags are:</p>
<dl> 
<dt><code>ZIP_FL_COMPRESSED</code></dt> 
<dd>Get the compressed data. This is only supported if the complete file data is requested (<var>start</var> == 0 and <var>length</var> == -1). This is not supported for changed data. Default is uncompressed.</dd> 
<dt><code>ZIP_FL_ENCRYPTED</code></dt> 
<dd>Get the encrypted data. (This flag implies <code>ZIP_FL_COMPRESSED</code>.) This is only supported if the complete file data is requested (<var>start</var> == 0 and <var>length</var> == -1). Default is decrypted.</dd> 
<dt><code>ZIP_FL_UNCHANGED</code></dt> 
<dd>Try to get the original data without any changes that may have been made to <var>srcarchive</var> after opening it.</dd>
</dl> <h2>RETURN VALUES</h2>
<p>Upon successful completion, the created source is returned. Otherwise, <code>NULL</code> is returned and the error code in <var>archive</var> or <var>error</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p><code>zip_source_zip_file</code>() and <code>zip_source_zip_file_create</code>() fail if:</p>
<dl> 
<dt>[<code>ZIP_ER_CHANGED</code>]</dt> 
<dd>Unchanged data was requested, but it is not available.</dd> 
<dt>[<code>ZIP_ER_INVAL</code>]</dt> 
<dd><var>srcarchive</var>, <var>srcidx</var>, <var>start</var>, or <var>length</var> are invalid.</dd> 
<dt>[<code>ZIP_ER_MEMORY</code>]</dt> 
<dd>Required memory could not be allocated.</dd>
</dl><p>Additionally, it can return all error codes from <code>zip_stat_index</code>() and <code>zip_fopen_index</code>().</p><h2>SEE ALSO</h2>
<p>libzip(3), zip_file_add(3), zip_file_replace(3), <a href="/docs/linux/man/5-zip_source/">zip_source</a>(5)</p> <h2>HISTORY</h2>
<p><code>zip_source_zip_file</code>() and <code>zip_source_zip_file_create</code>() were added in libzip 1.10.0.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
