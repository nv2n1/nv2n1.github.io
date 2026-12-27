---
title: "zip_file_replace(3)"
name: "zip_file_replace"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_file_replace/"
description: "zip_file_add, zip_file_replace – add file to zip archive or replace file in zip archive"
---

<p><code>zip_file_add</code>, <code>zip_file_replace</code> – add file to zip archive or replace file in zip archive</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
zip_int64_t
zip_file_add(zip_t *archive, const char *name, zip_source_t *source, zip_flags_t flags);
int
zip_file_replace(zip_t *archive, zip_uint64_t index, zip_source_t *source, zip_flags_t flags);</code></pre><h2>DESCRIPTION</h2>
<p>The function <code>zip_file_add</code>() adds a file to a zip archive, while <code>zip_file_replace</code>() replaces an existing file in a zip archive. The argument <var>archive</var> specifies the zip archive to which the file should be added. <var>name</var> is the file's name in the zip archive (for <code>zip_file_add</code>()), while <var>index</var> specifies which file should be replaced (for <code>zip_file_replace</code>()). The <var>flags</var> argument can be any combination of <code>ZIP_FL_OVERWRITE</code> with one of <code>ZIP_FL_ENC_*</code>:</p>
<dl> 
<dt><code>ZIP_FL_OVERWRITE</code></dt> 
<dd>Overwrite any existing file of the same name. For <code>zip_file_add</code> only.</dd> 
<dt><code>ZIP_FL_ENC_GUESS</code></dt> 
<dd>Guess encoding of <var>name</var> (default). (Only CP-437 and UTF-8 are recognized.)</dd> 
<dt><code>ZIP_FL_ENC_UTF_8</code></dt> 
<dd>Interpret <var>name</var> as UTF-8.</dd> 
<dt><code>ZIP_FL_ENC_CP437</code></dt> 
<dd>Interpret <var>name</var> as code page 437 (CP-437).</dd>
</dl><p>The data is obtained from the <var>source</var> argument, see <a href="/docs/linux/man/5-zip_source/">zip_source</a>(5).</p><p><i>NOTE</i>: zip_source_free(3) should not be called on a <var>source</var> after it was used successfully in a <code>zip_file_add</code> or <code>zip_file_replace</code> call.</p>
<p>Please also note that when using <code>zip_replace</code>, the target file's extra field information will be deleted since this usually is dependent on the file contents. If you want to keep them, query them beforehand with zip_file_extra_field_get(3) and restore them after <code>zip_replace</code> with zip_file_extra_field_set(3).</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, <code>zip_file_add</code>() returns the index of the new file in the archive, and <code>zip_file_replace</code>() returns 0. Otherwise, -1 is returned and the error code in <var>archive</var> is set to indicate the error.</p> <h2>EXAMPLES</h2> <pre>zip_source_t *s;
const char buf[]=&quot;teststring&quot;;

if ((s=zip_source_buffer(archive, buf, sizeof(buf), 0)) == NULL ||
    zip_file_add(archive, name, s, ZIP_FL_ENC_UTF_8) &lt; 0) {
    zip_source_free(s);
    printf(&quot;error adding file: %s\n&quot;, zip_strerror(archive));
}</pre> <h2>ERRORS</h2>
<p><code>zip_file_add</code>() and <code>zip_file_replace</code>() fail if:</p>
<dl> 
<dt>[<code>ZIP_ER_EXISTS</code>]</dt> 
<dd>There is already a file called <var>name</var> in the archive. (Only applies to <code>zip_file_add</code>(), and only if <code>ZIP_FL_OVERWRITE</code> is not provided).</dd> 
<dt>[<code>ZIP_ER_INVAL</code>]</dt> 
<dd><var>source</var> or <var>name</var> are <code>NULL</code>, or <var>index</var> is invalid.</dd> 
<dt>[<code>ZIP_ER_MEMORY</code>]</dt> 
<dd>Required memory could not be allocated.</dd> 
<dt>[<code>ZIP_ER_RDONLY</code>]</dt> 
<dd>Archive was opened in read-only mode.</dd>
</dl> <h2>SEE ALSO</h2>
<p>libzip(3), <a href="/docs/linux/man/5-zip_source/">zip_source</a>(5)</p> <h2>HISTORY</h2>
<p><code>zip_file_add</code>() and <code>zip_file_replace</code>() were added in libzip 0.11.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
