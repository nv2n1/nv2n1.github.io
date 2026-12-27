---
title: "zip_file_attributes_init(3)"
name: "zip_file_attributes_init"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_file_attributes_init/"
description: "zip_file_attributes_init – initialize zip file attributes structure"
---

<p><code>zip_file_attributes_init</code> – initialize zip file attributes structure</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
void
zip_file_attributes_init(zip_file_attributes_t *attributes);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>zip_file_attributes_init</code>() initializes a <var>zip_file_attributes_t</var> structure with default values. It must be called before modifying such a structure for the first time.</p> <h2>SEE ALSO</h2>
<p>libzip(3), zip_source_function(3)</p> <h2>HISTORY</h2>
<p><code>zip_file_attributes_init</code>() was added in libzip 1.7.0.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
