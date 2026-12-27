---
title: "zip_stat_init(3)"
name: "zip_stat_init"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_stat_init/"
description: "zip_stat_init – initialize zip_stat structure"
---

<p><code>zip_stat_init</code> – initialize zip_stat structure</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
void
zip_stat_init(zip_stat_t *sb);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>zip_stat_init</code>() function initializes the members of a struct zip_stat. The current members are described in zip_stat(3), but this function should be used to initialize it to make sure none are missed. The structure pointed to by <var>sb</var> must be allocated before calling <code>zip_stat_init</code>().</p>
<p>This function should be used by functions provided to zip_source_function(3) when returning <code>ZIP_SOURCE_STAT</code> information to make sure all fields are initialized.</p> <h2>RETURN VALUES</h2>
<p>If <var>sb</var> is valid, the function is always successful.</p> <h2>SEE ALSO</h2>
<p>libzip(3), zip_stat(3)</p> <h2>HISTORY</h2>
<p><code>zip_stat_init</code>() was added in libzip 0.8.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
