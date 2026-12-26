---

title: "gnutls_ocsp_req_add_cert(3)"
name: "gnutls_ocsp_req_add_cert"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_ocsp_req_add_cert/"
description: "gnutls_ocsp_req_add_cert – API function"
---

<p>gnutls_ocsp_req_add_cert – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/ocsp.h&gt;
int gnutls_ocsp_req_add_cert(gnutls_ocsp_req_t req, gnutls_digest_algorithm_t digest, gnutls_x509_crt_t issuer, gnutls_x509_crt_t cert);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_ocsp_req_t req</dt> 
<dd>should contain a <b>gnutls_ocsp_req_t</b> type</dd> 
<dt>gnutls_digest_algorithm_t digest</dt> 
<dd>hash algorithm, a <b>gnutls_digest_algorithm_t</b> value</dd> 
<dt>gnutls_x509_crt_t issuer</dt> 
<dd>issuer of <i>subject</i> certificate</dd> 
<dt>gnutls_x509_crt_t cert</dt> 
<dd>certificate to request status for</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will add another request to the OCSP request for a particular certificate. The issuer name hash, issuer key hash, and serial number fields is populated as follows. The issuer name and the serial number is taken from <i>cert</i> . The issuer key is taken from <i>issuer</i> . The hashed values will be hashed using the <i>digest</i> algorithm, normally <b>GNUTLS_DIG_SHA1</b>.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error code is returned.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
