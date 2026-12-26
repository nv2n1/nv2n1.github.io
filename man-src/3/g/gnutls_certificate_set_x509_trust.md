---

title: "gnutls_certificate_set_x509_trust(3)"
name: "gnutls_certificate_set_x509_trust"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_certificate_set_x509_trust/"
description: "gnutls_certificate_set_x509_trust – API function"
---

<p>gnutls_certificate_set_x509_trust – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_certificate_set_x509_trust(gnutls_certificate_credentials_t res, gnutls_x509_crt_t * ca_list, int ca_list_size);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_certificate_credentials_t res</dt> 
<dd>is a <b>gnutls_certificate_credentials_t</b> type.</dd> 
<dt>gnutls_x509_crt_t * ca_list</dt> 
<dd>is a list of trusted CAs</dd> 
<dt>int ca_list_size</dt> 
<dd>holds the size of the CA list</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function adds the trusted CAs in order to verify client or server certificates. In case of a client this is not required to be called if the certificates are not verified using <b>gnutls_certificate_verify_peers2()</b>. This function may be called multiple times.</p>
<p>In case of a server the CAs set here will be sent to the client if a certificate request is sent. This can be disabled using <b>gnutls_certificate_send_x509_rdn_sequence()</b>.</p> <h2>RETURNS</h2>
<p>the number of certificates processed or a negative error code on error.</p> <h2>SINCE</h2>
<p>2.4.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
