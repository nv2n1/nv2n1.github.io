---
title: "gnutls_x509_crt_import_url(3)"
name: "gnutls_x509_crt_import_url"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crt_import_url/"
description: "gnutls_x509_crt_import_url – API function"
---

<p>gnutls_x509_crt_import_url – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crt_import_url(gnutls_x509_crt_t crt, const char * url, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crt_t crt</dt> 
<dd>A certificate of type <b>gnutls_x509_crt_t</b></dd> 
<dt>const char * url</dt> 
<dd>A PKCS 11 url</dd> 
<dt>unsigned int flags</dt> 
<dd>One of GNUTLS_PKCS11_OBJ_* flags for PKCS<b>11</b> URLs or zero otherwise</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will import a certificate present in a PKCS<b>11</b> token or any type of back-end that supports URLs.</p>
<p>In previous versions of gnutls this function was named gnutls_x509_crt_import_pkcs11_url, and the old name is an alias to this one.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.4.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
