---
title: "zip_fread(3)"
name: "zip_fread"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_fread/"
description: "zip_fread – read from file"
---

<p><code>zip_fread</code> – read from file</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
zip_int64_t
zip_fread(zip_file_t *file, void *buf, zip_uint64_t nbytes);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>zip_fread</code>() function reads up to <var>nbytes</var> bytes from <var>file</var> into <var>buf</var> from the current position in the file (see zip_fseek(3)). After reading, the current position is updated by the number of bytes read.</p> <h2>RETURN VALUES</h2>
<p>If successful, the number of bytes actually read is returned. When <code>zip_fread</code>() is called after reaching the end of the file, 0 is returned. In case of error, -1 is returned.</p> <h2>SEE ALSO</h2>
<p>libzip(3), zip_fclose(3), zip_file_get_error(3), zip_fopen(3), zip_fseek(3)</p> <h2>HISTORY</h2>
<p><code>zip_fread</code>() was added in libzip 0.6. In libzip 0.10 the return type was changed from <var>ssize_t</var> to <var>zip_int64_t</var>. In libzip 0.10 the type of <var>nbytes</var> was changed from <var>size_t</var> to <var>zip_uint64_t</var>.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
