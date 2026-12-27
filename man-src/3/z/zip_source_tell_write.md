---
title: "zip_source_tell_write(3)"
name: "zip_source_tell_write"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_source_tell_write/"
description: "zip_source_tell_write – report current write offset in zip source"
---

<p><code>zip_source_tell_write</code> – report current write offset in zip source</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
zip_int64_t
zip_source_tell_write(zip_source_t *source);</code></pre><h2>DESCRIPTION</h2>
<p>The function <code>zip_source_tell_write</code>() returns the current write offset for <var>source</var>. The return value can be passed to zip_source_seek_write(3) with <var>whence</var> set to <code>SEEK_SET</code> to return to the same location in the source.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion the current write offset is returned. Otherwise, -1 is returned and the error information in <var>source</var> is set to indicate the error.</p> <h2>SEE ALSO</h2>
<p>libzip(3), <a href="/docs/linux/man/5-zip_source/">zip_source</a>(5), zip_source_begin_write(3), zip_source_commit_write(3), zip_source_rollback_write(3), zip_source_tell(3), zip_source_write(3)</p> <h2>HISTORY</h2>
<p><code>zip_source_tell_write</code>() was added in libzip 1.0.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
