---

title: "gnutls_x509_crt_verify(3)"
name: "gnutls_x509_crt_verify"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crt_verify/"
description: "gnutls_x509_crt_verify – API function"
---

<p>gnutls_x509_crt_verify – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crt_verify(gnutls_x509_crt_t cert, const gnutls_x509_crt_t * CA_list, unsigned CA_list_length, unsigned int flags, unsigned int * verify);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crt_t cert</dt> 
<dd>is the certificate to be verified</dd> 
<dt>const gnutls_x509_crt_t * CA_list</dt> 
<dd>is one certificate that is considered to be trusted one</dd> 
<dt>unsigned CA_list_length</dt> 
<dd>holds the number of CA certificate in CA_list</dd> 
<dt>unsigned int flags</dt> 
<dd>Flags that may be used to change the verification algorithm. Use OR of the gnutls_certificate_verify_flags enumerations.</dd> 
<dt>unsigned int * verify</dt> 
<dd>will hold the certificate verification output.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will try to verify the given certificate and return its status. Note that a verification error does not imply a negative return status. In that case the <i>verify</i> status is set.</p>
<p>The details of the verification are the same as in <b>gnutls_x509_trust_list_verify_crt2()</b>.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
