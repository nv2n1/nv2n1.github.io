---
title: "gnutls_certificate_get_x509_crt(3)"
name: "gnutls_certificate_get_x509_crt"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_certificate_get_x509_crt/"
description: "gnutls_certificate_get_x509_crt – API function"
---

<p>gnutls_certificate_get_x509_crt – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_certificate_get_x509_crt(gnutls_certificate_credentials_t res, unsigned index, gnutls_x509_crt_t ** crt_list, unsigned * crt_list_size);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_certificate_credentials_t res</dt> 
<dd>is a <b>gnutls_certificate_credentials_t</b> type.</dd> 
<dt>unsigned index</dt> 
<dd>The index of the certificate list to obtain.</dd> 
<dt>gnutls_x509_crt_t ** crt_list</dt> 
<dd>Where to store the certificate list.</dd> 
<dt>unsigned * crt_list_size</dt> 
<dd>Will hold the number of certificates.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Obtains a X.509 certificate list that has been stored in <i>res</i> with one of <b>gnutls_certificate_set_x509_key()</b>, <b>gnutls_certificate_set_key()</b>, <b>gnutls_certificate_set_x509_key_file()</b>, <b>gnutls_certificate_set_x509_key_file2()</b>, <b>gnutls_certificate_set_x509_key_mem()</b>, or <b>gnutls_certificate_set_x509_key_mem2()</b>. Each certificate in the returned certificate list must be deallocated with <b>gnutls_x509_crt_deinit()</b>, and the list itself must be freed with <b>gnutls_free()</b>.</p>
<p>The <i>index</i> matches the return value of <b>gnutls_certificate_set_x509_key()</b> and friends functions, when the <b>GNUTLS_CERTIFICATE_API_V2</b> flag is set.</p>
<p>If there is no certificate with the given index, <b>GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE</b> is returned. If the certificate with the given index is not a X.509 certificate, <b>GNUTLS_E_INVALID_REQUEST</b> is returned. The returned certificates must be deinitialized after use, and the <i>crt_list</i> pointer must be freed using <b>gnutls_free()</b>.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SUCCESS</b> (0) on success, or a negative error code.</p> <h2>SINCE</h2>
<p>3.4.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
