---

title: "gnutls_x509_crt_list_verify(3)"
name: "gnutls_x509_crt_list_verify"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crt_list_verify/"
description: "gnutls_x509_crt_list_verify – API function"
---

<p>gnutls_x509_crt_list_verify – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crt_list_verify(const gnutls_x509_crt_t * cert_list, unsigned cert_list_length, const gnutls_x509_crt_t * CA_list, unsigned CA_list_length, const gnutls_x509_crl_t * CRL_list, unsigned CRL_list_length, unsigned int flags, unsigned int * verify);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const gnutls_x509_crt_t * cert_list</dt> 
<dd>is the certificate list to be verified</dd> 
<dt>unsigned cert_list_length</dt> 
<dd>holds the number of certificate in cert_list</dd> 
<dt>const gnutls_x509_crt_t * CA_list</dt> 
<dd>is the CA list which will be used in verification</dd> 
<dt>unsigned CA_list_length</dt> 
<dd>holds the number of CA certificate in CA_list</dd> 
<dt>const gnutls_x509_crl_t * CRL_list</dt> 
<dd>holds a list of CRLs.</dd> 
<dt>unsigned CRL_list_length</dt> 
<dd>the length of CRL list.</dd> 
<dt>unsigned int flags</dt> 
<dd>Flags that may be used to change the verification algorithm. Use OR of the gnutls_certificate_verify_flags enumerations.</dd> 
<dt>unsigned int * verify</dt> 
<dd>will hold the certificate verification output.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will try to verify the given certificate list and return its status. The details of the verification are the same as in <b>gnutls_x509_trust_list_verify_crt2()</b>.</p>
<p>You must check the peer's name in order to check if the verified certificate belongs to the actual peer.</p>
<p>The certificate verification output will be put in <i>verify</i> and will be one or more of the gnutls_certificate_status_t enumerated elements bitwise or'd. For a more detailed verification status use <b>gnutls_x509_crt_verify()</b> per list element.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
