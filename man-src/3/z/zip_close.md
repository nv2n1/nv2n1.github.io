---
title: "zip_close(3)"
name: "zip_close"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_close/"
description: "zip_close – close zip archive"
---

<p><code>zip_close</code> – close zip archive</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
int
zip_close(zip_t *archive);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>zip_close</code>() function writes any changes made to <var>archive</var> to disk. If <var>archive</var> contains no files, the file is completely removed (no empty archive is written), unless the archive flag <code>ZIP_AFL_CREATE_OR_KEEP_FILE_FOR_EMPTY_ARCHIVE</code> is set. If successful, <var>archive</var> is freed. Otherwise <var>archive</var> is left unchanged and must still be freed.</p>
<p>To close and free a zip archive without saving changes, use zip_discard(3).</p>
<p>Progress updates for GUIs can be implemented using zip_register_progress_callback_with_state(3). Cancelling the write of an archive during <code>zip_close</code> can be implemented using zip_register_cancel_callback_with_state(3).</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion 0 is returned. Otherwise, -1 is returned and the error code in <var>archive</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p><code>zip_close</code>() will fail if:</p>
<dl> 
<dt>[<code>ZIP_ER_EOF</code>]</dt> 
<dd>Unexpected end-of-file found while reading from a file.</dd> 
<dt>[<code>ZIP_ER_INTERNAL</code>]</dt> 
<dd>The callback function of an added or replaced file returned an error but failed to report which.</dd> 
<dt>[<code>ZIP_ER_INVAL</code>]</dt> 
<dd>The <var>path</var> argument is <code>NULL</code>.</dd> 
<dt>[<code>ZIP_ER_MEMORY</code>]</dt> 
<dd>Required memory could not be allocated.</dd> 
<dt>[<code>ZIP_ER_NOZIP</code>]</dt> 
<dd>File is not a zip archive.</dd> 
<dt>[<code>ZIP_ER_READ</code>]</dt> 
<dd>A file read failed.</dd> 
<dt>[<code>ZIP_ER_RENAME</code>]</dt> 
<dd>A temporary file could not be renamed to its final name.</dd> 
<dt>[<code>ZIP_ER_SEEK</code>]</dt> 
<dd>A file seek failed.</dd> 
<dt>[<code>ZIP_ER_TMPOPEN</code>]</dt> 
<dd>A temporary file could not be created.</dd> 
<dt>[<code>ZIP_ER_WRITE</code>]</dt> 
<dd>A file write failed.</dd> 
<dt>[<code>ZIP_ER_ZLIB</code>]</dt> 
<dd>An error occurred while (de)compressing a stream with <a href="/docs/linux/man/3-zlib/">zlib</a>(3).</dd>
</dl><p>Additionally, any errors returned by the callback function for added or replaced files will be passed back.</p><h2>SEE ALSO</h2>
<p>libzip(3), zip_discard(3), zip_fdopen(3), zip_get_error(3), zip_open(3), zip_register_cancel_callback_with_state(3), zip_register_progress_callback_with_state(3), zip_set_archive_flag(3), zip_strerror(3)</p> <h2>HISTORY</h2>
<p><code>zip_close</code>() was added in libzip 0.6.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p> <h2>CAVEATS</h2>
<p>Please note that all indices, zip_stat(3) information and other data about the archive is invalid after <code>zip_close</code>. When you open the same file again, it will be a completely new <var>zip_t</var> structure.</p>
