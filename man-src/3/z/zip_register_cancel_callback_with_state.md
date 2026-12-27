---
title: "zip_register_cancel_callback_with_state(3)"
name: "zip_register_cancel_callback_with_state"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_register_cancel_callback_with_state/"
description: "zip_register_cancel_callback_with_state – allow cancelling during zip_close"
---

<p><code>zip_register_cancel_callback_with_state</code> – allow cancelling during zip_close</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
typedef int (*zip_cancel_callback)(zip_t *, void *);
void
zip_register_cancel_callback_with_state(zip_t *archive, zip_cancel_callback callback, void (*ud_free)(void *), void *ud);</code></pre><h2>DESCRIPTION</h2>
<p>This function can be used to cancel writing of a zip archive during zip_close(3).</p>
<p>The <code>zip_register_cancel_callback_with_state</code>() function registers a callback function <var>callback</var> for the zip archive <var>archive</var>. The <var>ud_free</var> function is called during cleanup for deleting the userdata supplied in <var>ud</var>.</p>
<p>The callback function is called during zip_close(3) in regular intervals (after every zip archive entry that's completely written to disk, and while writing data for entries) with zip archive <var>archive</var> and the user-provided user-data <var>ud</var> as arguments. When the callback function returns a non-zero value, writing is cancelled and zip_close(3) returns an error.</p>
<p>The callback function should be fast, since it will be called often.</p> <h2>SEE ALSO</h2>
<p>libzip(3), zip_close(3), zip_register_progress_callback_with_state(3)</p> <h2>HISTORY</h2>
<p><code>zip_register_cancel_callback_with_state</code>() was added in libzip 1.6.0.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
