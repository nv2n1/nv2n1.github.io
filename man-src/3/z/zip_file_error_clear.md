---
title: "zip_file_error_clear(3)"
name: "zip_file_error_clear"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_file_error_clear/"
description: "zip_error_clear, zip_file_error_clear – clear error state for archive or file"
---

<p><code>zip_error_clear</code>, <code>zip_file_error_clear</code> – clear error state for archive or file</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
void
zip_error_clear(zip_t *archive);
void
zip_file_error_clear(zip_file_t *file);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>zip_error_clear</code>() function clears the error state for the zip archive <var>archive</var>.</p>
<p>The <code>zip_file_error_clear</code>() function does the same for the zip file <var>file</var>.</p> <h2>SEE ALSO</h2>
<p>libzip(3), zip_get_error(3)</p> <h2>HISTORY</h2>
<p><code>zip_error_clear</code>() and <code>zip_file_error_clear</code>() were added in libzip 0.8.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
