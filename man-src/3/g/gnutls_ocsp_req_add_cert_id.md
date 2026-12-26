---

title: "gnutls_ocsp_req_add_cert_id(3)"
name: "gnutls_ocsp_req_add_cert_id"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_ocsp_req_add_cert_id/"
description: "gnutls_ocsp_req_add_cert_id – API function"
---

<p>gnutls_ocsp_req_add_cert_id – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/ocsp.h&gt;
int gnutls_ocsp_req_add_cert_id(gnutls_ocsp_req_t req, gnutls_digest_algorithm_t digest, const gnutls_datum_t * issuer_name_hash, const gnutls_datum_t * issuer_key_hash, const gnutls_datum_t * serial_number);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_ocsp_req_t req</dt> 
<dd>should contain a <b>gnutls_ocsp_req_t</b> type</dd> 
<dt>gnutls_digest_algorithm_t digest</dt> 
<dd>hash algorithm, a <b>gnutls_digest_algorithm_t</b> value</dd> 
<dt>const gnutls_datum_t * issuer_name_hash</dt> 
<dd>hash of issuer's DN</dd> 
<dt>const gnutls_datum_t * issuer_key_hash</dt> 
<dd>hash of issuer's public key</dd> 
<dt>const gnutls_datum_t * serial_number</dt> 
<dd>serial number of certificate to check</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will add another request to the OCSP request for a particular certificate having the issuer name hash of <br/> <i>issuer_name_hash</i> and issuer key hash of <i>issuer_key_hash</i> (both hashed using <i>digest</i> ) and serial number <i>serial_number</i> .</p>
<p>The information needed corresponds to the CertID structure:</p>
<p>&lt;informalexample&gt;&lt;programlisting&gt; CertID	 ::= SEQUENCE { hashAlgorithm AlgorithmIdentifier, issuerNameHash OCTET STRING, -- Hash of Issuer's DN issuerKeyHash OCTET STRING, -- Hash of Issuers public key serialNumber	CertificateSerialNumber } &lt;/programlisting&gt;&lt;/informalexample&gt;</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error code is returned.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
