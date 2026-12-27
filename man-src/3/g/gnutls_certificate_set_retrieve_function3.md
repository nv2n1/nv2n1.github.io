---
title: "gnutls_certificate_set_retrieve_function3(3)"
name: "gnutls_certificate_set_retrieve_function3"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_certificate_set_retrieve_function3/"
description: "gnutls_certificate_set_retrieve_function3 – API function"
---

<p>gnutls_certificate_set_retrieve_function3 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/abstract.h&gt;
void gnutls_certificate_set_retrieve_function3(gnutls_certificate_credentials_t cred, gnutls_certificate_retrieve_function3 * func);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_certificate_credentials_t cred</dt> 
<dd>is a <b>gnutls_certificate_credentials_t</b> type.</dd> 
<dt>gnutls_certificate_retrieve_function3 * func</dt> 
<dd>is the callback function</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function sets a callback to be called in order to retrieve the certificate and OCSP responses to be used in the handshake. <i>func</i> will be called only if the peer requests a certificate either during handshake or during post-handshake authentication.</p>
<p>The callback's function prototype is defined in `abstract.h':</p>
<p>int gnutls_certificate_retrieve_function3( gnutls_session_t, const struct gnutls_cert_retr_st *info, gnutls_pcert_st **certs, unsigned int *certs_length, gnutls_ocsp_data_st **ocsp, unsigned int *ocsp_length, gnutls_privkey_t *privkey, unsigned int *flags);</p>
<p>The info field of the callback contains: <br/> <i>req_ca_dn</i> which is a list with the CA names that the server considers trusted. This is a hint and typically the client should send a certificate that is signed by one of these CAs. These names, when available, are DER encoded. To get a more meaningful value use the function <b>gnutls_x509_rdn_get()</b>. <br/> <i>pk_algos</i> contains a list with server's acceptable public key algorithms. The certificate returned should support the server's given algorithms.</p>
<p>The callback should fill-in the following values:</p>
<p> <br/> <i>certs</i> should contain an allocated list of certificates and public keys. <br/> <i>certs_length</i> is the size of the previous list. <br/> <i>ocsp</i> should contain an allocated list of OCSP responses. <br/> <i>ocsp_length</i> is the size of the previous list. <br/> <i>privkey</i> is the private key.</p>
<p>If flags in the callback are set to <b>GNUTLS_CERT_RETR_DEINIT_ALL</b> then all provided values must be allocated using <b>gnutls_malloc()</b>, and will be released by gnutls; otherwise they will not be touched by gnutls.</p>
<p>The callback function should set the certificate and OCSP response list to be sent, and return 0 on success. If no certificates are available, the <i>certs_length</i> and <i>ocsp_length</i> should be set to zero. The return value (-1) indicates error and the handshake will be terminated. If both certificates are set in the credentials and a callback is available, the callback takes predence.</p>
<p>Raw public-keys: In case raw public-keys are negotiated as certificate type, certificates that would normally hold the public-key material are not available. In that case, <br/> <i>certs</i> contains an allocated list with only the public key. Since there is no certificate, there is also no certificate status. Therefore, OCSP information should not be set.</p> <h2>SINCE</h2>
<p>3.6.3</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
