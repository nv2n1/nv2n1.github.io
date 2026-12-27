---
title: "zip_set_file_compression(3)"
name: "zip_set_file_compression"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_set_file_compression/"
description: "zip_set_file_compression – set compression method for file in zip"
---

<p><code>zip_set_file_compression</code> – set compression method for file in zip</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
int
zip_set_file_compression(zip_t *archive, zip_uint64_t index, zip_int32_t comp, zip_uint32_t comp_flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>zip_set_file_compression</code>() function sets the compression method for the file at position <var>index</var> in the zip archive to <var>comp</var> with the compression method specific <var>comp_flags</var>. The <var>comp</var> is the same as returned by zip_stat(3). For the <var>comp</var> argument, currently only the following values are supported:</p>
<dl> 
<dt><code>ZIP_CM_DEFAULT</code></dt> 
<dd>default compression; currently the same as <code>ZIP_CM_DEFLATE</code>, but <var>flags</var> are ignored.</dd> 
<dt><code>ZIP_CM_STORE</code></dt> 
<dd>Store the file uncompressed.</dd> 
<dt><code>ZIP_CM_BZIP2</code></dt> 
<dd>Compress the file using the <a href="/docs/linux/man/1-bzip2/">bzip2</a>(1) algorithm.</dd> 
<dt><code>ZIP_CM_DEFLATE</code></dt> 
<dd>Deflate the file with the <a href="/docs/linux/man/3-zlib/">zlib</a>(3) algorithm and default options.</dd> 
<dt><code>ZIP_CM_XZ</code></dt> 
<dd>Use the <a href="/docs/linux/man/1-xz/">xz</a>(1) algorithm for compression</dd> 
<dt><code>ZIP_CM_ZSTD</code></dt> 
<dd>Use the <a href="/docs/linux/man/1-zstd/">zstd</a>(1) algorithm for compression</dd>
</dl>
<p><i>NOTE</i>: Only the deflate and store methods can be assumed to be universally supported.</p>
<p>The <var>comp_flags</var> argument defines the compression level. This value is dependent on the compression algorithm. In general, lower numbers mean faster de/compression and higher numbers mean slower de/compression. For <code>ZIP_CM_BZIP</code>, <code>ZIP_CM_DEFLATE</code>, and <code>ZIP_CM_XZ</code> 1 is the fastest compression and 9 the best, 0 chooses the default. For <code>ZIP_CM_ZSTD</code> possible values are ZSTD_minCLevel(3) to ZSTD_maxCLevel(3); negative values must be cast to <var>zip_uint32_t</var>.</p>
<p>Further compression method specific flags might be added over time.</p>
<p>The current compression method for a file in a zip archive can be determined using zip_stat(3).</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion 0 is returned. Otherwise, -1 is returned and the error information in <var>archive</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p><code>zip_set_file_compression</code>() fails if:</p>
<dl> 
<dt>[<code>ZIP_ER_COMPNOTSUPP</code>]</dt> 
<dd>Unsupported compression method requested.</dd> 
<dt>[<code>ZIP_ER_INVAL</code>]</dt> 
<dd><var>index</var> is not a valid file index in <var>archive</var>, or the argument combination is invalid.</dd> 
<dt>[<code>ZIP_ER_RDONLY</code>]</dt> 
<dd>Read-only zip file, no changes allowed.</dd>
</dl> <h2>SEE ALSO</h2>
<p>libzip(3), zip_compression_method_supported(3), zip_stat(3)</p> <h2>HISTORY</h2>
<p><code>zip_set_file_compression</code>() was added in libzip 0.11.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
