---

title: "gnutls_x509_crq_verify(3)"
name: "gnutls_x509_crq_verify"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crq_verify/"
description: "gnutls_x509_crq_verify – API function"
---

<p>gnutls_x509_crq_verify – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crq_verify(gnutls_x509_crq_t crq, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crq_t crq</dt> 
<dd>is the crq to be verified</dd> 
<dt>unsigned int flags</dt> 
<dd>Flags that may be used to change the verification algorithm. Use OR of the gnutls_certificate_verify_flags enumerations.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will verify self signature in the certificate request and return its status.</p> <h2>RETURNS</h2>
<p>In case of a verification failure <b>GNUTLS_E_PK_SIG_VERIFY_FAILED</b> is returned, and zero or positive code on success.</p>
<p>Since 2.12.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
