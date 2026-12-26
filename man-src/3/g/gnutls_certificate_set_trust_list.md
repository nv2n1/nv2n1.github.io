---

title: "gnutls_certificate_set_trust_list(3)"
name: "gnutls_certificate_set_trust_list"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_certificate_set_trust_list/"
description: "gnutls_certificate_set_trust_list – API function"
---

<p>gnutls_certificate_set_trust_list – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
void gnutls_certificate_set_trust_list(gnutls_certificate_credentials_t res, gnutls_x509_trust_list_t tlist, unsigned flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_certificate_credentials_t res</dt> 
<dd>is a <b>gnutls_certificate_credentials_t</b> type.</dd> 
<dt>gnutls_x509_trust_list_t tlist</dt> 
<dd>is a <b>gnutls_x509_trust_list_t</b> type</dd> 
<dt>unsigned flags</dt> 
<dd>must be zero</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function sets a trust list in the gnutls_certificate_credentials_t type.</p>
<p>Note that the <i>tlist</i> will become part of the credentials structure and must not be deallocated. It will be automatically deallocated when the <i>res</i> structure is deinitialized.</p> <h2>SINCE</h2>
<p>3.2.2</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
