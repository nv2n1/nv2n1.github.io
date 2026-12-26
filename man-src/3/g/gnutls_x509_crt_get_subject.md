---

title: "gnutls_x509_crt_get_subject(3)"
name: "gnutls_x509_crt_get_subject"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crt_get_subject/"
description: "gnutls_x509_crt_get_subject – API function"
---

<p>gnutls_x509_crt_get_subject – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crt_get_subject(gnutls_x509_crt_t cert, gnutls_x509_dn_t * dn);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crt_t cert</dt> 
<dd>should contain a <b>gnutls_x509_crt_t</b> type</dd> 
<dt>gnutls_x509_dn_t * dn</dt> 
<dd>output variable with pointer to uint8_t DN.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Return the Certificate's Subject DN as a <b>gnutls_x509_dn_t</b> data type, that can be decoded using <b>gnutls_x509_dn_get_rdn_ava()</b>.</p>
<p>Note that <i>dn</i> should be treated as constant. Because it points into the <i>cert</i> object, you should not use <i>dn</i> after <i>cert</i> is deallocated.</p> <h2>RETURNS</h2>
<p>Returns 0 on success, or an error code.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
