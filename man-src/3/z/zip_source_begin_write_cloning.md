---
title: "zip_source_begin_write_cloning(3)"
name: "zip_source_begin_write_cloning"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_source_begin_write_cloning/"
description: "zip_source_begin_write, zip_source_begin_write_cloning – prepare zip source for writing"
---

<p><code>zip_source_begin_write</code>, <code>zip_source_begin_write_cloning</code> – prepare zip source for writing</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
int
zip_source_begin_write(zip_source_t *source);
int
zip_source_begin_write_cloning(zip_source_t *source, zip_uint64_t offset);</code></pre><h2>DESCRIPTION</h2>
<p>The functions <code>zip_source_begin_write</code>() and <code>zip_source_begin_write_cloning</code>() prepare <var>source</var> for writing. Usually this involves creating temporary files or allocating buffers.</p>
<p><code>zip_source_begin_write_cloning</code>() preserves the first <var>offset</var> bytes of the original file. This is done efficiently, and writes to <var>source</var> won't overwrite the original data until <code>zip_commit_write</code>() is called.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion 0 is returned. Otherwise, -1 is returned and the error information in <var>source</var> is set to indicate the error.</p> <h2>SEE ALSO</h2>
<p>libzip(3), <a href="/docs/linux/man/5-zip_source/">zip_source</a>(5), zip_source_commit_write(3), zip_source_rollback_write(3), zip_source_seek_write(3), zip_source_tell_write(3), zip_source_write(3)</p> <h2>HISTORY</h2>
<p><code>zip_source_begin_write</code>() was added in libzip 1.0.</p>
<p><code>zip_source_begin_write_cloning</code>() was added in libzip 1.4.0.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
