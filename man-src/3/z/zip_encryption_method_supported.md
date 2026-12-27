---
title: "zip_encryption_method_supported(3)"
name: "zip_encryption_method_supported"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_encryption_method_supported/"
description: "zip_encryption_method_supported – return if an encryption method is supported"
---

<p><code>zip_encryption_method_supported</code> – return if an encryption method is supported</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
int
zip_encryption_method_supported(zip_int16_t method, int encrypt);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>zip_encryption_method_supported</code>() returns if the encryption method <var>method</var> is supported for encryption (if <var>encrypt</var> is zero) or decryption (otherwise).</p> <h2>RETURN VALUES</h2>
<p>Returns 1 if the method is supported, 0 otherwise.</p> <h2>SEE ALSO</h2>
<p>libzip(3), zip_compression_method_supported(3), zip_file_set_encryption(3)</p> <h2>HISTORY</h2>
<p><code>zip_encryption_method_supported</code>() was added in libzip 1.7.0.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
