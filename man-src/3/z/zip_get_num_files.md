---
title: "zip_get_num_files(3)"
name: "zip_get_num_files"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_get_num_files/"
description: "zip_get_num_files – get number of files in archive (obsolete interface)"
---

<p><code>zip_get_num_files</code> – get number of files in archive (obsolete interface)</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
int
zip_get_num_files(zip_t *archive);</code></pre><h2>DESCRIPTION</h2>
<p><i>This function is deprecated</i>. <i>Use</i> zip_get_num_entries(3) <i>instead</i>.</p>
<p>The <code>zip_get_num_files</code>() function returns the number of files in <var>archive</var>.</p> <h2>RETURN VALUES</h2>
<p><code>zip_get_num_files</code>() returns the number of files in the zip archive, or -1 if <var>archive</var> is <code>NULL</code>.</p> <h2>SEE ALSO</h2>
<p>libzip(3), zip_fopen_index(3), zip_stat_index(3)</p> <h2>HISTORY</h2>
<p><code>zip_get_num_files</code>() was added in libzip 0.6. It was deprecated in libzip 0.11, use <code>zip_get_num_entries</code>(<var>instead</var>) instead.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
