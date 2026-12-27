---
title: "gnutls_pem_base64_encode2(3)"
name: "gnutls_pem_base64_encode2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pem_base64_encode2/"
description: "gnutls_pem_base64_encode2 – API function"
---

<p>gnutls_pem_base64_encode2 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_pem_base64_encode2(const char * header, const gnutls_datum_t * data, gnutls_datum_t * result);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * header</dt> 
<dd>is a message to be put in the encoded header (may be <b>NULL</b>)</dd> 
<dt>const gnutls_datum_t * data</dt> 
<dd>contains the raw data</dd> 
<dt>gnutls_datum_t * result</dt> 
<dd>will hold the newly allocated encoded data</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will convert the given data to printable data, using the base64 encoding. This is the encoding used in PEM messages. This function will allocate the required memory to hold the encoded data.</p>
<p>You should use <b>gnutls_free()</b> to free the returned data.</p>
<p>Note, that prior to GnuTLS 3.4.0 this function was available under the name <b>gnutls_pem_base64_encode_alloc()</b>. There is compatibility macro pointing to this function.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise an error code is returned.</p> <h2>SINCE</h2>
<p>3.4.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
