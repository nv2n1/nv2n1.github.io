---

title: "gnutls_x509_crl_get_issuer_dn(3)"
name: "gnutls_x509_crl_get_issuer_dn"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crl_get_issuer_dn/"
description: "gnutls_x509_crl_get_issuer_dn – API function"
---

<p>gnutls_x509_crl_get_issuer_dn – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crl_get_issuer_dn(gnutls_x509_crl_t crl, char * buf, size_t * sizeof_buf);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crl_t crl</dt> 
<dd>should contain a gnutls_x509_crl_t type</dd> 
<dt>char * buf</dt> 
<dd>a pointer to a structure to hold the peer's name (may be null)</dd> 
<dt>size_t * sizeof_buf</dt> 
<dd>initially holds the size of <i>buf</i></dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will copy the name of the CRL issuer in the provided buffer. The name will be in the form &quot;C=xxxx,O=yyyy,CN=zzzz&quot; as described in RFC4514. The output string will be ASCII or UTF-8 encoded, depending on the certificate data.</p>
<p>If buf is <b>NULL</b> then only the size will be filled.</p>
<p>This function does not output a fully RFC4514 compliant string, if that is required see <b>gnutls_x509_crl_get_issuer_dn3()</b>.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SHORT_MEMORY_BUFFER</b> if the provided buffer is not long enough, and in that case the sizeof_buf will be updated with the required size, and 0 on success.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
