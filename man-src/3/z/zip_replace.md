---
title: "zip_replace(3)"
name: "zip_replace"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_replace/"
description: "zip_add, zip_replace – add file to zip archive or replace file in zip archive (obsolete interface)"
---

<p><code>zip_add</code>, <code>zip_replace</code> – add file to zip archive or replace file in zip archive (obsolete interface)</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
zip_int64_t
zip_add(zip_t *archive, const char *name, zip_source_t *source);
int
zip_replace(zip_t *archive, zip_uint64_t index, zip_source_t *source);</code></pre><h2>DESCRIPTION</h2>
<p>The function <code>zip_add</code>() is the obsolete version of zip_file_add(3). It is the same as calling zip_file_add(3) with an empty <var>flags</var> argument. Similarly, the <code>zip_replace</code>() function is the obsolete version of zip_file_replace(3). It is the same as calling zip_file_replace(3) with an empty <var>flags</var> argument.</p> <h2>SEE ALSO</h2>
<p>libzip(3), zip_file_add(3), zip_file_replace(3)</p> <h2>HISTORY</h2>
<p><code>zip_add</code>() was added in libzip 0.6. In libzip 0.10 the return type was changed from <var>int</var> to <var>zip_int64_t</var>. It was deprecated in libzip 0.11, use <code>zip_file_add</code>() instead.</p>
<p><code>zip_replace</code>() was added in libzip 0.6. In libzip 0.10 the type of <var>index</var> was changed from <var>int</var> to <var>zip_uint64_t</var>. It was deprecated in libzip 0.11, use <code>zip_file_replace</code>() instead.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
