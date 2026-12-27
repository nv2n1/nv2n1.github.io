---
title: "zip_compression_method_supported(3)"
name: "zip_compression_method_supported"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_compression_method_supported/"
description: "zip_compression_method_supported – return if a compression method is supported"
---

<p><code>zip_compression_method_supported</code> – return if a compression method is supported</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
int
zip_compression_method_supported(zip_int32_t method, int compress);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>zip_compression_method_supported</code>() returns if the compression method <var>method</var> is supported for compression (if <var>compress</var> is zero) or decompression (otherwise).</p> <h2>RETURN VALUES</h2>
<p>Returns 1 if the method is supported, 0 otherwise.</p> <h2>SEE ALSO</h2>
<p>libzip(3), zip_encryption_method_supported(3), zip_set_file_compression(3)</p> <h2>HISTORY</h2>
<p><code>zip_compression_method_supported</code>() was added in libzip 1.7.0.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
