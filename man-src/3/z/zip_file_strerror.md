---
title: "zip_file_strerror(3)"
name: "zip_file_strerror"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_file_strerror/"
description: "zip_file_strerror, zip_strerror – get string representation for a zip error"
---

<p><code>zip_file_strerror</code>, <code>zip_strerror</code> – get string representation for a zip error</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
const char *
zip_file_strerror(zip_file_t *file);
const char *
zip_strerror(zip_t *archive);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>zip_strerror</code>() function returns a string describing the last error for the zip archive <var>archive</var>, while the <code>zip_file_strerror</code>() function does the same for a zip file <var>file</var> (one file in an archive). The returned string must not be modified or freed, and becomes invalid when <var>archive</var> or <var>file</var>, respectively, is closed or on the next call to <code>zip_strerror</code>() or <code>zip_file_strerror</code>(), respectively, for the same archive.</p> <h2>RETURN VALUES</h2>
<p><code>zip_file_strerror</code>() and <code>zip_strerror</code>() return a pointer to the error string.</p> <h2>SEE ALSO</h2>
<p>libzip(3), zip_error_strerror(3)</p> <h2>HISTORY</h2>
<p><code>zip_file_strerror</code>() and <code>zip_strerror</code>() were added in libzip 0.6.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
