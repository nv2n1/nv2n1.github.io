---
title: "zip_file_is_seekable(3)"
name: "zip_file_is_seekable"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_file_is_seekable/"
description: "zip_fseek, zip_file_is_seekable – seek in file"
---

<p><code>zip_fseek</code>, <code>zip_file_is_seekable</code> – seek in file</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
zip_int8_t
zip_fseek(zip_file_t *file, zip_int64_t offset, int whence);
int
zip_file_is_seekable(zip_file_t *file);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>zip_fseek</code>() function seeks to the specified <var>offset</var> relative to <var>whence</var>, just like <a href="/docs/linux/man/3-fseek/">fseek</a>(3).</p>
<p><code>zip_fseek</code> only works on uncompressed (stored), unencrypted data. When called on compressed or encrypted data it will return an error.</p>
<p>The <code>zip_file_is_seekable</code>() function returns 1 if a file is seekable.</p> <h2>RETURN VALUES</h2>
<p>If successful, <code>zip_fseek</code>() returns 0. Otherwise, -1 is returned.</p>
<p><code>zip_file_is_seekable</code>() returns 1 if a file is seekable and 0 if not. On an invalid argument, it returns -1.</p> <h2>SEE ALSO</h2>
<p>libzip(3), zip_fclose(3), zip_file_get_error(3), zip_fopen(3), zip_fread(3), zip_ftell(3)</p> <h2>HISTORY</h2>
<p><code>zip_fseek</code>() was added in libzip 1.2.0. <code>zip_file_is_seekable</code>() was added in libzip 1.9.0.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
