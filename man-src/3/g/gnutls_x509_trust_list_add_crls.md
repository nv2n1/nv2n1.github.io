---

title: "gnutls_x509_trust_list_add_crls(3)"
name: "gnutls_x509_trust_list_add_crls"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_trust_list_add_crls/"
description: "gnutls_x509_trust_list_add_crls – API function"
---

<p>gnutls_x509_trust_list_add_crls – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_trust_list_add_crls(gnutls_x509_trust_list_t list, const gnutls_x509_crl_t * crl_list, unsigned crl_size, unsigned int flags, unsigned int verification_flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_trust_list_t list</dt> 
<dd>The list</dd> 
<dt>const gnutls_x509_crl_t * crl_list</dt> 
<dd>A list of CRLs</dd> 
<dt>unsigned crl_size</dt> 
<dd>The length of the CRL list</dd> 
<dt>unsigned int flags</dt> 
<dd>flags from <b>gnutls_trust_list_flags_t</b></dd> 
<dt>unsigned int verification_flags</dt> 
<dd>gnutls_certificate_verify_flags if flags specifies GNUTLS_TL_VERIFY_CRL</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will add the given certificate revocation lists to the trusted list. The CRLs in <i>crl_list</i> must not be deinitialized during the lifetime of <i>list</i> .</p>
<p>This function must be called after <b>gnutls_x509_trust_list_add_cas()</b> to allow verifying the CRLs for validity. If the flag <b>GNUTLS_TL_NO_DUPLICATES</b> is given, then the final CRL list will not contain duplicate entries.</p>
<p>If the flag <b>GNUTLS_TL_NO_DUPLICATES</b> is given, <b>gnutls_x509_trust_list_deinit()</b> must be called with parameter <i>all</i> being 1.</p>
<p>If flag <b>GNUTLS_TL_VERIFY_CRL</b> is given the CRLs will be verified before being added, and if verification fails, they will be skipped.</p> <h2>RETURNS</h2>
<p>The number of added elements is returned; that includes duplicate entries.</p> <h2>SINCE</h2>
<p>3.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
