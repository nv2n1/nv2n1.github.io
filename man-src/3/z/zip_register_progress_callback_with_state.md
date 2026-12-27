---
title: "zip_register_progress_callback_with_state(3)"
name: "zip_register_progress_callback_with_state"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_register_progress_callback_with_state/"
description: "zip_register_progress_callback_with_state – provide updates during zip_close"
---

<p><code>zip_register_progress_callback_with_state</code> – provide updates during zip_close</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
typedef void (*zip_progress_callback)(zip_t *, double, void *);
void
zip_register_progress_callback_with_state(zip_t *archive, double precision, zip_progress_callback callback, void (*ud_free)(void *), void *ud);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>zip_register_progress_callback_with_state</code>() function registers a callback function <var>callback</var> for the zip archive <var>archive</var>. The <var>precision</var> argument is a double in the range from 0.00 to 1.0 that defines the smallest change for which the callback should be called (to avoid too frequent calls). The <var>ud_free</var> function is called during cleanup for deleting the userdata supplied in <var>ud</var>.</p>
<p>The callback function is called during zip_close(3) in regular intervals (after every zip archive entry that's completely written to disk, and while writing data for entries) with zip archive <var>archive</var>, the current progression state as a <var>double</var>, and the user-provided user-data <var>ud</var> as arguments. The progression state is a <var>double</var> in the range from 0.0 to 1.0. This can be used to provide progress indicators for user interfaces.</p> <h2>SEE ALSO</h2>
<p>libzip(3), zip_close(3), zip_register_cancel_callback_with_state(3)</p> <h2>HISTORY</h2>
<p><code>zip_register_progress_callback_with_state</code>() was added in libzip 1.3.0.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
