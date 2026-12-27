---
title: "zip_source_file_create(3)"
name: "zip_source_file_create"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_source_file_create/"
description: "zip_source_file, zip_source_file_create – create data source from a file"
---

<p><code>zip_source_file</code>, <code>zip_source_file_create</code> – create data source from a file</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
zip_source_t *
zip_source_file(zip_t *archive, const char *fname, zip_uint64_t start, zip_int64_t len);
zip_source_t *
zip_source_file_create(const char *fname, zip_uint64_t start, zip_int64_t len, zip_error_t *error);</code></pre><h2>DESCRIPTION</h2>
<p>The functions <code>zip_source_file</code>() and <code>zip_source_file_create</code>() create a zip source from a file. They open <var>fname</var> and read <var>len</var> bytes from offset <var>start</var> from it.</p>
<p>When passing <code>ZIP_LENGTH_TO_END</code> (or -1, which is deprecated) as <var>len</var>, <code>zip_source_file</code> determines the file size when it is called and uses that as the expected file size. If the file size grows between creating and reading from the source, the additional data is ignored. If the file shrinks, <code>libzip</code> treats it as an error (<code>ZIP_ER_DATA_LENGTH</code>).</p>
<p>When passing <code>ZIP_LENGTH_UNCHECKED</code> as <var>len</var>, <code>zip_source_file</code> assumes the file's size is unknown. Reading from the source returns as much data as is there at that time (usually when calling zip_close(3)).</p>
<p><code>libzip</code> can do various optimizations if the size of a source is known when it's created, so <code>ZIP_LENGTH_TO_END</code> is preferable. If you deal with files that are likely to change while you are processing them, you can use the less efficient <code>ZIP_LENGTH_UNCHECKED</code>.</p>
<p>If the file supports seek, the source can be used to open a zip archive from.</p>
<p>The file is opened and read when the data from the source is used, usually by <code>zip_close</code>() or <code>zip_open_from_source</code>().</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, the created source is returned. Otherwise, <code>NULL</code> is returned and the error code in <var>archive</var> or <var>error</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p><code>zip_source_file</code>() and <code>zip_source_file_create</code>() fail if:</p>
<dl> 
<dt>[<code>ZIP_ER_INVAL</code>]</dt> 
<dd><var>fname</var>, <var>start</var>, or <var>len</var> are invalid.</dd> 
<dt>[<code>ZIP_ER_MEMORY</code>]</dt> 
<dd>Required memory could not be allocated.</dd> 
<dt>[<code>ZIP_ER_OPEN</code>]</dt> 
<dd>Opening <var>fname</var> failed.</dd>
</dl> <h2>SEE ALSO</h2>
<p>libzip(3), zip_file_add(3), zip_file_replace(3), <a href="/docs/linux/man/5-zip_source/">zip_source</a>(5)</p> <h2>HISTORY</h2>
<p><code>zip_source_file</code>() and <code>zip_source_file_create</code>() were added in libzip 1.0.</p>
<p><code>ZIP_LENGTH_TO_END</code> and <code>ZIP_LENGTH_UNCHECKED</code> were added in libzip 1.10.1.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
