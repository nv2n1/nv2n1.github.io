---
title: "zip_source_seek_write(3)"
name: "zip_source_seek_write"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_source_seek_write/"
description: "zip_source_seek_write – set write offset in zip source"
---

<p><code>zip_source_seek_write</code> – set write offset in zip source</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
int
zip_source_seek_write(zip_source_t *source, zip_int64_t offset, int whence);</code></pre><h2>DESCRIPTION</h2>
<p>The function <code>zip_source_seek_write</code>() sets the current write offset for <var>source</var>. Just like in <a href="/docs/linux/man/3-fseek/">fseek</a>(3), depending on the <var>whence</var> argument, the <var>offset</var> is counted relative from:</p> <dl> 
<dt><code>SEEK_SET</code></dt> 
<dd>start of file</dd> 
<dt><code>SEEK_CUR</code></dt> 
<dd>current write offset in file</dd> 
<dt><code>SEEK_END</code></dt> 
<dd>end of file</dd>
</dl> <h2>RETURN VALUES</h2>
<p>Upon successful completion 0 is returned. Otherwise, -1 is returned and the error information in <var>source</var> is set to indicate the error.</p> <h2>SEE ALSO</h2>
<p>libzip(3), <a href="/docs/linux/man/5-zip_source/">zip_source</a>(5), zip_source_begin_write(3), zip_source_commit_write(3), zip_source_rollback_write(3), zip_source_tell_write(3), zip_source_write(3)</p> <h2>HISTORY</h2>
<p><code>zip_source_seek_write</code>() was added in libzip 1.0.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
