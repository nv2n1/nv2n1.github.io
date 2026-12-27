---
title: "zip_file_error_get(3)"
name: "zip_file_error_get"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_file_error_get/"
description: "zip_error_get, zip_file_error_get – get error codes for archive or file (obsolete interface)"
---

<p><code>zip_error_get</code>, <code>zip_file_error_get</code> – get error codes for archive or file (obsolete interface)</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
void
zip_error_get(zip_t *archive, int *zep, int *sep);
void
zip_file_error_get(zip_file_t *file, int *zep, int *sep);</code></pre><h2>DESCRIPTION</h2>
<p>The functions <code>zip_error_get</code>() and <code>zip_file_error_get</code>() are deprecated. Use zip_error_code_system(3), zip_error_code_zip(3), zip_file_get_error(3), and zip_get_error(3) instead.</p>
<p>For <code>zip_error_get</code>(), replace</p> <pre>int ze, se;
zip_error_get(za, &amp;ze, &amp;se);</pre><p>with</p><pre>int ze, se;
zip_error_t *error = zip_get_error(za);
ze = zip_error_code_zip(error);
se = zip_error_code_system(error);</pre><p>For <code>zip_file_error_get</code>(), replace</p><pre>int ze, se;
zip_file_error_get(zf, &amp;ze, &amp;se);</pre><p>with</p><pre>int ze, se;
zip_error_t *error = zip_file_get_error(zf);
ze = zip_error_code_zip(error);
se = zip_error_code_system(error);</pre> <h2>SEE ALSO</h2>
<p>libzip(3), zip_error_code_system(3), zip_error_code_zip(3), zip_file_get_error(3), zip_get_error(3)</p> <h2>HISTORY</h2>
<p><code>zip_error_get</code>() was added in libzip 0.6. It was deprecated in libzip 1.0, use <code>zip_get_error</code>(), <code>zip_error_code_zip</code>(), / <code>zip_error_code_system</code>() instead.</p>
<p><code>zip_file_error_get</code>() was added in libzip 0.6. It was deprecated in libzip 1.0, use <code>zip_file_get_error</code>(), <code>zip_error_code_zip</code>(), / <code>zip_error_code_system</code>() instead.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
