---
title: "zip_source_win32handle_create(3)"
name: "zip_source_win32handle_create"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_source_win32handle_create/"
description: "zip_source_win32handle, zip_source_win32handle_create – create data source from a Windows file handle"
---

<p><code>zip_source_win32handle</code>, <code>zip_source_win32handle_create</code> – create data source from a Windows file handle</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
zip_source_t *
zip_source_win32handle(zip_t *archive, HANDLE h, zip_uint64_t start, zip_int64_t len);
zip_source_t *
zip_source_win32handle_create(HANDLE h, zip_uint64_t start, zip_int64_t len, zip_error_t *error);</code></pre><h2>DESCRIPTION</h2>
<p>The functions <code>zip_source_win32handle</code>() and <code>zip_source_win32handle_create</code>() create a zip source from a Windows file handle. They read <var>len</var> bytes from offset <var>start</var> from it. If <var>len</var> is 0 or -1, the whole file (starting from <var>start</var>) is used.</p>
<p>If the file supports seek, the source can be used to open a zip archive from.</p>
<p>The file is opened and read when the data from the source is used, usually by <code>zip_close</code>() or <code>zip_open_from_source</code>().</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, the created source is returned. Otherwise, <code>NULL</code> is returned and the error code in <var>archive</var> or <var>error</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p><code>zip_source_w32handle</code>() and <code>zip_source_w32handle_create</code>() fail if:</p>
<dl> 
<dt>[<code>ZIP_ER_INVAL</code>]</dt> 
<dd><var>h</var>, <var>start</var>, or <var>len</var> are invalid.</dd> 
<dt>[<code>ZIP_ER_MEMORY</code>]</dt> 
<dd>Required memory could not be allocated.</dd>
</dl> <h2>SEE ALSO</h2>
<p>libzip(3), zip_file_add(3), zip_file_replace(3), <a href="/docs/linux/man/5-zip_source/">zip_source</a>(5), zip_source_win32a(3), zip_source_win32w(3)</p> <h2>HISTORY</h2>
<p><code>zip_source_win32handle</code>() and <code>zip_source_win32handle_create</code>() were added in libzip 1.0.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
