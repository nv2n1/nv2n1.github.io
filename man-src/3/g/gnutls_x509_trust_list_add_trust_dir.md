---

title: "gnutls_x509_trust_list_add_trust_dir(3)"
name: "gnutls_x509_trust_list_add_trust_dir"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_trust_list_add_trust_dir/"
description: "gnutls_x509_trust_list_add_trust_dir – API function"
---

<p>gnutls_x509_trust_list_add_trust_dir – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_trust_list_add_trust_dir(gnutls_x509_trust_list_t list, const char * ca_dir, const char * crl_dir, gnutls_x509_crt_fmt_t type, unsigned int tl_flags, unsigned int tl_vflags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_trust_list_t list</dt> 
<dd>The list</dd> 
<dt>const char * ca_dir</dt> 
<dd>A directory containing the CAs (optional)</dd> 
<dt>const char * crl_dir</dt> 
<dd>A directory containing a list of CRLs (optional)</dd> 
<dt>gnutls_x509_crt_fmt_t type</dt> 
<dd>The format of the certificates</dd> 
<dt>unsigned int tl_flags</dt> 
<dd>flags from <b>gnutls_trust_list_flags_t</b></dd> 
<dt>unsigned int tl_vflags</dt> 
<dd>gnutls_certificate_verify_flags if flags specifies GNUTLS_TL_VERIFY_CRL</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will add the given certificate authorities to the trusted list. Only directories are accepted by this function.</p> <h2>RETURNS</h2>
<p>The number of added elements is returned.</p> <h2>SINCE</h2>
<p>3.3.6</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
