---
title: "zip_add_dir(3)"
name: "zip_add_dir"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_add_dir/"
description: "zip_add_dir – add directory to zip archive (obsolete interface)"
---

<p><code>zip_add_dir</code> – add directory to zip archive (obsolete interface)</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
zip_int64_t
zip_add_dir(zip_t *archive, const char *name);</code></pre><h2>DESCRIPTION</h2>
<p>The function <code>zip_add_dir</code>() is the obsolete version of zip_dir_add(3). It is the same as calling zip_dir_add(3) with an empty flags argument.</p> <h2>SEE ALSO</h2>
<p>libzip(3), zip_dir_add(3)</p> <h2>HISTORY</h2>
<p><code>zip_add_dir</code>() was added in libzip 0.8. In libzip 0.10 the return type was changed from <var>int</var> to <var>zip_int64_t</var>. It was deprecated in libzip 0.11, use <code>zip_dir_add</code>() instead.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
