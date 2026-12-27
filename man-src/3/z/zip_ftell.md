---
title: "zip_ftell(3)"
name: "zip_ftell"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_ftell/"
description: "zip_ftell – tell position in file"
---

<p><code>zip_ftell</code> – tell position in file</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
zip_int64_t
zip_ftell(zip_file_t *file);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>zip_ftell</code>() function reports the current offset in the file.</p> <h2>RETURN VALUES</h2>
<p>If successful, <code>zip_ftell</code> returns the current file position. Otherwise, -1 is returned.</p> <h2>SEE ALSO</h2>
<p>libzip(3), zip_fclose(3), zip_file_get_error(3), zip_fopen(3), zip_fread(3), zip_fseek(3)</p> <h2>HISTORY</h2>
<p><code>zip_ftell</code>() was added in libzip 1.2.0.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
