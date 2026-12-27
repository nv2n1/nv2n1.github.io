---
title: "gnutls_certificate_set_flags(3)"
name: "gnutls_certificate_set_flags"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_certificate_set_flags/"
description: "gnutls_certificate_set_flags – API function"
---

<p>gnutls_certificate_set_flags – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
void gnutls_certificate_set_flags(gnutls_certificate_credentials_t res, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_certificate_credentials_t res</dt> 
<dd>is a gnutls_certificate_credentials_t type</dd> 
<dt>unsigned int flags</dt> 
<dd>are the flags of <b>gnutls_certificate_flags</b> type</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will set flags to tweak the operation of the credentials structure. See the <b>gnutls_certificate_flags</b> enumerations for more information on the available flags.</p> <h2>SINCE</h2>
<p>3.4.7</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
