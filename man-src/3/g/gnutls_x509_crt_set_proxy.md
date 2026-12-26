---

title: "gnutls_x509_crt_set_proxy(3)"
name: "gnutls_x509_crt_set_proxy"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crt_set_proxy/"
description: "gnutls_x509_crt_set_proxy – API function"
---

<p>gnutls_x509_crt_set_proxy – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crt_set_proxy(gnutls_x509_crt_t crt, int pathLenConstraint, const char * policyLanguage, const char * policy, size_t sizeof_policy);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crt_t crt</dt> 
<dd>a certificate of type <b>gnutls_x509_crt_t</b></dd> 
<dt>int pathLenConstraint</dt> 
<dd>non-negative error codes indicate maximum length of path, and negative error codes indicate that the pathLenConstraints field should not be present.</dd> 
<dt>const char * policyLanguage</dt> 
<dd>OID describing the language of <i>policy</i> .</dd> 
<dt>const char * policy</dt> 
<dd>uint8_t byte array with policy language, can be <b>NULL</b></dd> 
<dt>size_t sizeof_policy</dt> 
<dd>size of <i>policy</i> .</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will set the proxyCertInfo extension.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
