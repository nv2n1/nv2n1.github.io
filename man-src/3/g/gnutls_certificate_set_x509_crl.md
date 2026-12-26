---

title: "gnutls_certificate_set_x509_crl(3)"
name: "gnutls_certificate_set_x509_crl"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_certificate_set_x509_crl/"
description: "gnutls_certificate_set_x509_crl – API function"
---

<p>gnutls_certificate_set_x509_crl – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_certificate_set_x509_crl(gnutls_certificate_credentials_t res, gnutls_x509_crl_t * crl_list, int crl_list_size);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_certificate_credentials_t res</dt> 
<dd>is a <b>gnutls_certificate_credentials_t</b> type.</dd> 
<dt>gnutls_x509_crl_t * crl_list</dt> 
<dd>is a list of trusted CRLs. They should have been verified before.</dd> 
<dt>int crl_list_size</dt> 
<dd>holds the size of the crl_list</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function adds the trusted CRLs in order to verify client or server certificates. In case of a client this is not required to be called if the certificates are not verified using <b>gnutls_certificate_verify_peers2()</b>. This function may be called multiple times.</p> <h2>RETURNS</h2>
<p>number of CRLs processed, or a negative error code on error.</p> <h2>SINCE</h2>
<p>2.4.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
