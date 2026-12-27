---
title: "gnutls_pkcs7_verify_direct(3)"
name: "gnutls_pkcs7_verify_direct"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pkcs7_verify_direct/"
description: "gnutls_pkcs7_verify_direct – API function"
---

<p>gnutls_pkcs7_verify_direct – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/pkcs7.h&gt;
int gnutls_pkcs7_verify_direct(gnutls_pkcs7_t pkcs7, gnutls_x509_crt_t signer, unsigned idx, const gnutls_datum_t * data, unsigned flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pkcs7_t pkcs7</dt> 
<dd>should contain a <b>gnutls_pkcs7_t</b> type</dd> 
<dt>gnutls_x509_crt_t signer</dt> 
<dd>the certificate believed to have signed the structure</dd> 
<dt>unsigned idx</dt> 
<dd>the index of the signature info to check</dd> 
<dt>const gnutls_datum_t * data</dt> 
<dd>The data to be verified or <b>NULL</b></dd> 
<dt>unsigned flags</dt> 
<dd>Zero or an OR list of <b>gnutls_certificate_verify_flags</b></dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will verify the provided data against the signature present in the SignedData of the PKCS <b>7</b> structure. If the data provided are NULL then the data in the encapsulatedContent field will be used instead.</p>
<p>Note that, unlike <b>gnutls_pkcs7_verify()</b> this function does not verify the key purpose of the signer. It is expected for the caller to verify the intended purpose of the <b>signer</b> -e.g., via <b>gnutls_x509_crt_get_key_purpose_oid()</b>, or <b>gnutls_x509_crt_check_key_purpose()</b>.</p>
<p>Note also, that since GnuTLS 3.5.6 this function introduces checks in the end certificate ( <i>signer</i> ), including time checks and key usage checks.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value. A verification error results to a <b>GNUTLS_E_PK_SIG_VERIFY_FAILED</b> and the lack of encapsulated data to verify to a <b>GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE</b>.</p> <h2>SINCE</h2>
<p>3.4.2</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
