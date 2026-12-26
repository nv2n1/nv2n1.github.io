---

title: "gnutls_certificate_set_verify_flags(3)"
name: "gnutls_certificate_set_verify_flags"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_certificate_set_verify_flags/"
description: "gnutls_certificate_set_verify_flags – API function"
---

<p>gnutls_certificate_set_verify_flags – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
void gnutls_certificate_set_verify_flags(gnutls_certificate_credentials_t res, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_certificate_credentials_t res</dt> 
<dd>is a gnutls_certificate_credentials_t type</dd> 
<dt>unsigned int flags</dt> 
<dd>are the flags</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will set the flags to be used for verification of certificates and override any defaults. The provided flags must be an OR of the <b>gnutls_certificate_verify_flags</b> enumerations.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
