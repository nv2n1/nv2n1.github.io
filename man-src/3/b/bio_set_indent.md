---
title: "BIO_set_indent(3)"
name: "bio_set_indent"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio_set_indent/"
description: "BIO_f_prefix, BIO_set_prefix, BIO_set_indent, BIO_get_indent – prefix BIO filter"
---

<p>BIO_f_prefix, BIO_set_prefix, BIO_set_indent, BIO_get_indent – prefix BIO filter</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/bio.h&gt;
 const BIO_METHOD *BIO_f_prefix(void);
 long BIO_set_prefix(BIO *b, const char *prefix);
 long BIO_set_indent(BIO *b, long indent);
 long BIO_get_indent(BIO *b);</code></pre><h2>DESCRIPTION</h2>
<p><b>BIO_f_cipher()</b> returns the prefix BIO method. This is a filter for text output, where each line gets automatically prefixed and indented according to user input.</p>
<p>The prefix and the indentation are combined. For each line of output going through this filter, the prefix is output first, then the amount of additional spaces indicated by the indentation, and then the line itself.</p>
<p>By default, there is no prefix, and indentation is set to 0.</p>
<p><b>BIO_set_prefix()</b> sets the prefix to be used for future lines of text, using <i>prefix</i>. <i>prefix</i> may be NULL, signifying that there should be no prefix. If <i>prefix</i> isn't NULL, this function makes a copy of it.</p>
<p><b>BIO_set_indent()</b> sets the indentation to be used for future lines of text, using <i>indent</i>. Negative values are not allowed.</p>
<p><b>BIO_get_indent()</b> gets the current indentation.</p> <h2>NOTES</h2>
<p><b>BIO_set_prefix()</b>, <b>BIO_set_indent()</b> and <b>BIO_get_indent()</b> are implemented as macros.</p> <h2>RETURN VALUES</h2>
<p><b>BIO_f_prefix()</b> returns the prefix BIO method.</p>
<p><b>BIO_set_prefix()</b> returns 1 if the prefix was correctly set, or &lt;=0 on failure.</p>
<p><b>BIO_set_indent()</b> returns 1 if the prefix was correctly set, or &lt;=0 on failure.</p>
<p><b>BIO_get_indent()</b> returns the current indentation, or a negative value for failure.</p> <h2>SEE ALSO</h2>
<p><b>bio</b>(7)</p> <h2>HISTORY</h2>
<p><b>BIO_get_indent()</b>, <b>BIO_set_indent()</b>, <b>BIO_set_prefix()</b> were added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2019-2025 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
