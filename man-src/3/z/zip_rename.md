---
title: "zip_rename(3)"
name: "zip_rename"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_rename/"
description: "zip_rename – rename file in zip archive (obsolete interface)"
---

<p><code>zip_rename</code> – rename file in zip archive (obsolete interface)</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
int
zip_rename(zip_t *archive, zip_uint64_t index, const char *name);</code></pre><h2>DESCRIPTION</h2>
<p><code>zip_rename</code>() is the obsolete version of zip_file_rename(3). It is the same as calling zip_file_rename(3) with an empty flags argument.</p> <h2>SEE ALSO</h2>
<p>libzip(3), zip_file_rename(3)</p> <h2>HISTORY</h2>
<p><code>zip_rename</code>() was added in libzip 0.6. In libzip 0.10 the type of <var>index</var> was changed from <var>int</var> to <var>zip_uint64_t</var>. It was deprecated in libzip 0.11, use <code>zip_file_rename</code>() instead.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
