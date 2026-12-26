---

title: "gnutls_ocsp_resp_get_certs(3)"
name: "gnutls_ocsp_resp_get_certs"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_ocsp_resp_get_certs/"
description: "gnutls_ocsp_resp_get_certs – API function"
---

<p>gnutls_ocsp_resp_get_certs – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/ocsp.h&gt;
int gnutls_ocsp_resp_get_certs(gnutls_ocsp_resp_const_t resp, gnutls_x509_crt_t ** certs, size_t * ncerts);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_ocsp_resp_const_t resp</dt> 
<dd>should contain a <b>gnutls_ocsp_resp_t</b> type</dd> 
<dt>gnutls_x509_crt_t ** certs</dt> 
<dd>newly allocated array with <b>gnutls_x509_crt_t</b> certificates</dd> 
<dt>size_t * ncerts</dt> 
<dd>output variable with number of allocated certs.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will extract the X.509 certificates found in the Basic OCSP Response. The <i>certs</i> output variable will hold a newly allocated zero-terminated array with X.509 certificates.</p>
<p>Every certificate in the array needs to be de-allocated with <b>gnutls_x509_crt_deinit()</b> and the array itself must be freed using <b>gnutls_free()</b>.</p>
<p>Both the <i>certs</i> and <i>ncerts</i> variables may be NULL. Then the function will work as normal but will not return the NULL:d information. This can be used to get the number of certificates only, or to just get the certificate array without its size.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
