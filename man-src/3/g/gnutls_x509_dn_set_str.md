---
title: "gnutls_x509_dn_set_str(3)"
name: "gnutls_x509_dn_set_str"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_dn_set_str/"
description: "gnutls_x509_dn_set_str – API function"
---

<p>gnutls_x509_dn_set_str – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_dn_set_str(gnutls_x509_dn_t dn, const char * str, const char ** err);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_dn_t dn</dt> 
<dd>a pointer to DN</dd> 
<dt>const char * str</dt> 
<dd>a comma separated DN string (RFC4514)</dd> 
<dt>const char ** err</dt> 
<dd>indicates the error position (if any)</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will set the DN on the provided DN structure. The input string should be plain ASCII or UTF-8 encoded. On DN parsing error <b>GNUTLS_E_PARSING_ERROR</b> is returned.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.5.3</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
