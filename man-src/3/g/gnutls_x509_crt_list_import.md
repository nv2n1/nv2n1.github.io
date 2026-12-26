---

title: "gnutls_x509_crt_list_import(3)"
name: "gnutls_x509_crt_list_import"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crt_list_import/"
description: "gnutls_x509_crt_list_import – API function"
---

<p>gnutls_x509_crt_list_import – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crt_list_import(gnutls_x509_crt_t * certs, unsigned int * cert_max, const gnutls_datum_t * data, gnutls_x509_crt_fmt_t format, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crt_t * certs</dt> 
<dd>Indicates where the parsed list will be copied to. Must not be initialized.</dd> 
<dt>unsigned int * cert_max</dt> 
<dd>Initially must hold the maximum number of certs. It will be updated with the number of certs available.</dd> 
<dt>const gnutls_datum_t * data</dt> 
<dd>The PEM encoded certificate.</dd> 
<dt>gnutls_x509_crt_fmt_t format</dt> 
<dd>One of DER or PEM.</dd> 
<dt>unsigned int flags</dt> 
<dd>must be (0) or an OR'd sequence of gnutls_certificate_import_flags.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will convert the given PEM encoded certificate list to the native gnutls_x509_crt_t format. The output will be stored in <i>certs</i> . They will be automatically initialized.</p>
<p>The flag <b>GNUTLS_X509_CRT_LIST_IMPORT_FAIL_IF_EXCEED</b> will cause import to fail if the certificates in the provided buffer are more than the available structures. The <b>GNUTLS_X509_CRT_LIST_FAIL_IF_UNSORTED</b> flag will cause the function to fail if the provided list is not sorted from subject to issuer.</p>
<p>If the Certificate is PEM encoded it should have a header of &quot;X509 CERTIFICATE&quot;, or &quot;CERTIFICATE&quot;.</p> <h2>RETURNS</h2>
<p>the number of certificates read or a negative error value.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
