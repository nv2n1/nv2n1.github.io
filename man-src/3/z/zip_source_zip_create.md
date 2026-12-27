---
title: "zip_source_zip_create(3)"
name: "zip_source_zip_create"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_source_zip_create/"
description: "zip_source_zip, zip_source_zip_create – create data source from zip file (obsolete interface)"
---

<p><code>zip_source_zip</code>, <code>zip_source_zip_create</code> – create data source from zip file (obsolete interface)</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
zip_source_t *
zip_source_zip(zip_t *archive, zip_t *srcarchive, zip_uint64_t srcidx, zip_flags_t flags, zip_uint64_t start, zip_int64_t len);
zip_source_t *
zip_source_zip_create(zip_t *srcarchive, zip_uint64_t srcidx, zip_flags_t flags, zip_uint64_t start, zip_int64_t len, zip_error_t *error);</code></pre><h2>DESCRIPTION</h2>
<p>The functions <code>zip_source_zip</code>() and <code>zip_source_zip_create</code>() are the obsolete versions of zip_source_zip_file(3) or zip_source_zip_file_create(3) respectively. If you want to get the compressed data of the complete file, use</p>
<p><code>zip_source_zip_file(za, source_archive, source_index, ZIP_FL_COMPRESSED, 0, -1, NULL)</code></p>
<p>The functions <code>zip_source_zip</code>() and <code>zip_source_zip_create</code>() create a zip source from a file in a zip archive. The <var>srcarchive</var> argument is the (open) zip archive containing the source zip file at index <var>srcidx</var>. <var>len</var> bytes from offset <var>start</var> will be used in the zip_source. If <var>len</var> is 0 or -1, the rest of the file, starting from <var>start</var>, is used. If <var>start</var> is zero and <var>len</var> is -1, the whole file will be copied without decompressing it.</p>
<p>Supported flags are:</p>
<dl> 
<dt><code>ZIP_FL_UNCHANGED</code></dt> 
<dd>Try to get the original data without any changes that may have been made to <var>srcarchive</var> after opening it.</dd>
</dl> <h2>RETURN VALUES</h2>
<p>Upon successful completion, the created source is returned. Otherwise, <code>NULL</code> is returned and the error code in <var>archive</var> or <var>error</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p><code>zip_source_zip</code>() and <code>zip_source_zip_create</code>() fail if:</p>
<dl> 
<dt>[<code>ZIP_ER_CHANGED</code>]</dt> 
<dd>Unchanged data was requested, but it is not available.</dd> 
<dt>[<code>ZIP_ER_INVAL</code>]</dt> 
<dd><var>srcarchive</var>, <var>srcidx</var>, <var>start</var>, or <var>len</var> are invalid.</dd> 
<dt>[<code>ZIP_ER_MEMORY</code>]</dt> 
<dd>Required memory could not be allocated.</dd>
</dl><p>Additionally, it can return all error codes from <code>zip_stat_index</code>() and <code>zip_fopen_index</code>().</p><h2>SEE ALSO</h2>
<p>libzip(3), zip_file_add(3), zip_file_replace(3), <a href="/docs/linux/man/5-zip_source/">zip_source</a>(5)</p> <h2>HISTORY</h2>
<p><code>zip_source_zip</code>() was added in libzip 1.0. <code>zip_source_zip_create</code>() was added in libzip 1.8.0. Both were deprecated in libzip 1.10.0. Use <code>zip_source_zip_file</code>() or <code>zip_source_zip_file_create</code>() instead.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
