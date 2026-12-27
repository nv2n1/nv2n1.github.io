---
title: "zip_get_file_comment(3)"
name: "zip_get_file_comment"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_get_file_comment/"
description: "zip_get_file_comment – get comment for file in zip (obsolete interface)"
---

<p><code>zip_get_file_comment</code> – get comment for file in zip (obsolete interface)</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
const char *
zip_get_file_comment(zip_t *archive, zip_uint64_t index, int *lenp, int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>zip_get_file_comment</code>() function is the obsolete version of zip_file_get_comment(3). The only differences are the types of the <var>lenp</var> and <var>flags</var> arguments.</p> <h2>SEE ALSO</h2>
<p>libzip(3), zip_file_get_comment(3)</p> <h2>HISTORY</h2>
<p><code>zip_get_file_comment</code>() was added in libzip 0.7. In libzip 0.10 the type of <var>index</var> was changed from <var>int</var> to <var>zip_uint64_t</var>. It was deprecated in libzip 0.11, use <code>zip_file_get_comment</code>() instead.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
