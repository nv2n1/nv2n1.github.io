---

title: "gnutls_certificate_set_retrieve_function(3)"
name: "gnutls_certificate_set_retrieve_function"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_certificate_set_retrieve_function/"
description: "gnutls_certificate_set_retrieve_function – API function"
---

<p>gnutls_certificate_set_retrieve_function – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
void gnutls_certificate_set_retrieve_function(gnutls_certificate_credentials_t cred, gnutls_certificate_retrieve_function * func);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_certificate_credentials_t cred</dt> 
<dd>is a <b>gnutls_certificate_credentials_t</b> type.</dd> 
<dt>gnutls_certificate_retrieve_function * func</dt> 
<dd>is the callback function</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function sets a callback to be called in order to retrieve the certificate to be used in the handshake. The callback will take control only if a certificate is requested by the peer. You are advised to use <b>gnutls_certificate_set_retrieve_function2()</b> because it is much more efficient in the processing it requires from gnutls.</p>
<p>The callback's function prototype is: int (*callback)(gnutls_session_t, const gnutls_datum_t* req_ca_dn, int nreqs, const gnutls_pk_algorithm_t* pk_algos, int pk_algos_length, gnutls_retr2_st* st);</p>
<p> <br/> <i>req_ca_dn</i> is only used in X.509 certificates. Contains a list with the CA names that the server considers trusted. This is a hint and typically the client should send a certificate that is signed by one of these CAs. These names, when available, are DER encoded. To get a more meaningful value use the function <b>gnutls_x509_rdn_get()</b>.</p>
<p> <br/> <i>pk_algos</i> contains a list with server's acceptable public key algorithms. The certificate returned should support the server's given algorithms.</p>
<p> <br/> <i>st</i> should contain the certificates and private keys.</p>
<p>If the callback function is provided then gnutls will call it, in the handshake, after the certificate request message has been received.</p>
<p>In server side pk_algos and req_ca_dn are NULL.</p>
<p>The callback function should set the certificate list to be sent, and return 0 on success. If no certificate was selected then the number of certificates should be set to zero. The value (-1) indicates error and the handshake will be terminated. If both certificates are set in the credentials and a callback is available, the callback takes predence.</p> <h2>SINCE</h2>
<p>3.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
