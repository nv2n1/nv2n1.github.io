---

title: "gnutls_ocsp_resp_verify(3)"
name: "gnutls_ocsp_resp_verify"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_ocsp_resp_verify/"
description: "gnutls_ocsp_resp_verify – API function"
---

<p>gnutls_ocsp_resp_verify – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/ocsp.h&gt;
int gnutls_ocsp_resp_verify(gnutls_ocsp_resp_const_t resp, gnutls_x509_trust_list_t trustlist, unsigned int * verify, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_ocsp_resp_const_t resp</dt> 
<dd>should contain a <b>gnutls_ocsp_resp_t</b> type</dd> 
<dt>gnutls_x509_trust_list_t trustlist</dt> 
<dd>trust anchors as a <b>gnutls_x509_trust_list_t</b> type</dd> 
<dt>unsigned int * verify</dt> 
<dd>output variable with verification status, an <b>gnutls_ocsp_verify_reason_t</b></dd> 
<dt>unsigned int flags</dt> 
<dd>verification flags from <b>gnutls_certificate_verify_flags</b></dd>
</dl> <h2>DESCRIPTION</h2>
<p>Verify signature of the Basic OCSP Response against the public key in the certificate of a trusted signer. The <i>trustlist</i> should be populated with trust anchors. The function will extract the signer certificate from the Basic OCSP Response and will verify it against the <i>trustlist</i> . A trusted signer is a certificate that is either in <i>trustlist</i> , or it is signed directly by a certificate in <br/> <i>trustlist</i> and has the id-ad-ocspSigning Extended Key Usage bit set.</p>
<p>The output <i>verify</i> variable will hold verification status codes (e.g., <b>GNUTLS_OCSP_VERIFY_SIGNER_NOT_FOUND</b>, <b>GNUTLS_OCSP_VERIFY_INSECURE_ALGORITHM</b>) which are only valid if the function returned <b>GNUTLS_E_SUCCESS</b>.</p>
<p>Note that the function returns <b>GNUTLS_E_SUCCESS</b> even when verification failed. The caller must always inspect the <i>verify</i> variable to find out the verification status.</p>
<p>The <i>flags</i> variable should be 0 for now.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
