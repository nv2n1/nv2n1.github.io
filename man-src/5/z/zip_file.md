---
title: "zip_file(5)"
name: "zip_file"
section: "5"
letter: "z"
url: "/docs/linux/man/5-zip_file/"
description: "zip_file – file in archive"
---

<p><code>zip_file</code> – file in archive</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
zip_file_t *file;</code></pre><h2>DESCRIPTION</h2>
<p>A <code>zip_file</code> represents a file inside an archive, opened for reading. It is created with zip_fopen(3), zip_fopen_index(3), zip_fopen_encrypted(3), or zip_fopen_index_encrypted(3).</p>
<p>Data is accessed with zip_fread(3), zip_file_is_seekable(3), zip_ftell(3), or zip_fseek(3).</p>
<p>It is closed with zip_fclose(3).</p>
<p>If the containing <var>zip_t</var> is closed, all further uses of the <var>zip_file_t</var> return an error. It is a convenience wrapper around a <var>zip_source_t</var> as created by zip_source_zip(3).</p> <h2>SEE ALSO</h2>
<p>zip_fclose(3), zip_file_is_seekable(3), zip_fopen(3), zip_fopen_encrypted(3), zip_fopen_index(3), zip_fopen_index_encrypted(3,) zip_fread(3), zip_fseek(3), zip_ftell(3), zip_source_zip(3),</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
