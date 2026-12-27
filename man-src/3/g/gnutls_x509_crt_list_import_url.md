---
title: "gnutls_x509_crt_list_import_url(3)"
name: "gnutls_x509_crt_list_import_url"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crt_list_import_url/"
description: "gnutls_x509_crt_list_import_url – API function"
---

<p>gnutls_x509_crt_list_import_url – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crt_list_import_url(gnutls_x509_crt_t ** certs, unsigned int * size, const char * url, gnutls_pin_callback_t pin_fn, void * pin_fn_userdata, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crt_t ** certs</dt> 
<dd>Will hold the allocated certificate list.</dd> 
<dt>unsigned int * size</dt> 
<dd>It will contain the size of the list.</dd> 
<dt>const char * url</dt> 
<dd>A PKCS 11 url</dd> 
<dt>gnutls_pin_callback_t pin_fn</dt> 
<dd>a PIN callback if not globally set</dd> 
<dt>void * pin_fn_userdata</dt> 
<dd>parameter for the PIN callback</dd> 
<dt>unsigned int flags</dt> 
<dd>One of GNUTLS_PKCS11_OBJ_* flags for PKCS<b>11</b> URLs or zero otherwise</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will import a certificate chain present in a PKCS<b>11</b> token or any type of back-end that supports URLs. The certificates must be deinitialized afterwards using <b>gnutls_x509_crt_deinit()</b> and the returned pointer must be freed using <b>gnutls_free()</b>.</p>
<p>The URI provided must be the first certificate in the chain; subsequent certificates will be retrieved using <b>gnutls_pkcs11_get_raw_issuer()</b> or equivalent functionality for the supported URI.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.6.3</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
