---
title: "zip_set_file_comment(3)"
name: "zip_set_file_comment"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_set_file_comment/"
description: "zip_set_file_comment – set comment for file in zip (obsolete interface)"
---

<p><code>zip_set_file_comment</code> – set comment for file in zip (obsolete interface)</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
int
zip_set_file_comment(zip_t *archive, zip_uint64_t index, const char *comment, int len);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>zip_set_file_comment</code>() function is the obsolete version of zip_file_set_comment(3). The only differences are the type of the <var>len</var> argument and the additional <var>flags</var> argument. <code>zip_set_file_comment</code>() is the same as calling zip_file_set_comment(3) with an empty <var>flags</var> argument.</p> <h2>SEE ALSO</h2>
<p>libzip(3), zip_file_set_comment(3)</p> <h2>HISTORY</h2>
<p><code>zip_set_file_comment</code>() was added in libzip 0.7. In libzip 0.10 the type of <var>index</var> was changed from <var>int</var> to <var>zip_uint64_t</var>. It was deprecated in libzip 0.11, use <code>zip_file_set_comment</code>() instead.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
