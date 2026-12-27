---
title: "zip_fclose(3)"
name: "zip_fclose"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_fclose/"
description: "zip_fclose – close file in zip archive"
---

<p><code>zip_fclose</code> – close file in zip archive</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
int
zip_fclose(zip_file_t *file);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>zip_fclose</code>() function closes <var>file</var> and frees the memory allocated for it.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion 0 is returned. Otherwise, the error code is returned.</p> <h2>SEE ALSO</h2>
<p>libzip(3), zip_fopen(3), zip_fread(3), zip_fseek(3)</p> <h2>HISTORY</h2>
<p><code>zip_fclose</code>() was added in libzip 0.6.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
