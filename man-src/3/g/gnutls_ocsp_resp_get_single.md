---

title: "gnutls_ocsp_resp_get_single(3)"
name: "gnutls_ocsp_resp_get_single"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_ocsp_resp_get_single/"
description: "gnutls_ocsp_resp_get_single – API function"
---

<p>gnutls_ocsp_resp_get_single – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/ocsp.h&gt;
int gnutls_ocsp_resp_get_single(gnutls_ocsp_resp_const_t resp, unsigned indx, gnutls_digest_algorithm_t * digest, gnutls_datum_t * issuer_name_hash, gnutls_datum_t * issuer_key_hash, gnutls_datum_t * serial_number, unsigned int * cert_status, time_t * this_update, time_t * next_update, time_t * revocation_time, unsigned int * revocation_reason);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_ocsp_resp_const_t resp</dt> 
<dd>should contain a <b>gnutls_ocsp_resp_t</b> type</dd> 
<dt>unsigned indx</dt> 
<dd>Specifies response number to get. Use (0) to get the first one.</dd> 
<dt>gnutls_digest_algorithm_t * digest</dt> 
<dd>output variable with <b>gnutls_digest_algorithm_t</b> hash algorithm</dd> 
<dt>gnutls_datum_t * issuer_name_hash</dt> 
<dd>output buffer with hash of issuer's DN</dd> 
<dt>gnutls_datum_t * issuer_key_hash</dt> 
<dd>output buffer with hash of issuer's public key</dd> 
<dt>gnutls_datum_t * serial_number</dt> 
<dd>output buffer with serial number of certificate to check</dd> 
<dt>unsigned int * cert_status</dt> 
<dd>a certificate status, a <b>gnutls_ocsp_cert_status_t</b> enum.</dd> 
<dt>time_t * this_update</dt> 
<dd>time at which the status is known to be correct.</dd> 
<dt>time_t * next_update</dt> 
<dd>when newer information will be available, or (time_t)-1 if unspecified</dd> 
<dt>time_t * revocation_time</dt> 
<dd>when <i>cert_status</i> is <b>GNUTLS_OCSP_CERT_REVOKED</b>, holds time of revocation.</dd> 
<dt>unsigned int * revocation_reason</dt> 
<dd>revocation reason, a <b>gnutls_x509_crl_reason_t</b> enum.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return the certificate information of the <br/> <i>indx</i> 'ed response in the Basic OCSP Response <i>resp</i> . The information returned corresponds to the OCSP SingleResponse structure except the final singleExtensions.</p>
<p>Each of the pointers to output variables may be NULL to indicate that the caller is not interested in that value.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error code is returned. If you have reached the last CertID available <b>GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE</b> will be returned.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
