---

title: "gnutls_certificate_type_get_id(3)"
name: "gnutls_certificate_type_get_id"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_certificate_type_get_id/"
description: "gnutls_certificate_type_get_id – API function"
---

<p>gnutls_certificate_type_get_id – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
gnutls_certificate_type_t gnutls_certificate_type_get_id(const char * name);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * name</dt> 
<dd>is a certificate type name</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The names are compared in a case insensitive way.</p> <h2>RETURNS</h2>
<p>a <b>gnutls_certificate_type_t</b> for the specified in a string certificate type, or <b>GNUTLS_CRT_UNKNOWN</b> on error.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
