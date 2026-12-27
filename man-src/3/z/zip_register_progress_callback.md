---
title: "zip_register_progress_callback(3)"
name: "zip_register_progress_callback"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_register_progress_callback/"
description: "zip_register_progress_callback – provide updates during zip_close (obsolete interface)"
---

<p><code>zip_register_progress_callback</code> – provide updates during zip_close (obsolete interface)</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
typedef void (*zip_progress_callback_t)(double);
void
zip_register_progress_callback(zip_t *archive, zip_progress_callback_t progress_callback);</code></pre><h2>DESCRIPTION</h2>
<p>The function <code>zip_register_progress_callback</code>() is the obsolete version of zip_register_progress_callback_with_state(3).</p>
<p>The <code>zip_register_progress_callback</code>() function registers a callback function <var>progress_callback</var> for the zip archive <var>archive</var>. This function is called during zip_close(3) after every zip archive entry that's completely written to disk. The value is a <var>double</var> in the range from 0.0 to 1.0. This can be used to provide progress indicators for user interfaces.</p> <h2>SEE ALSO</h2>
<p>libzip(3), zip_close(3)</p> <h2>HISTORY</h2>
<p><code>zip_register_progress_callback</code>() was added in libzip 1.2.0. It was deprecated in libzip 1.3.0, use <code>zip_register_progress_callback_with_state</code>() instead.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
