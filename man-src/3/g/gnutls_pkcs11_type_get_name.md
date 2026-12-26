---

title: "gnutls_pkcs11_type_get_name(3)"
name: "gnutls_pkcs11_type_get_name"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pkcs11_type_get_name/"
description: "gnutls_pkcs11_type_get_name – API function"
---

<p>gnutls_pkcs11_type_get_name – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/pkcs11.h&gt;
const char * gnutls_pkcs11_type_get_name(gnutls_pkcs11_obj_type_t type);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pkcs11_obj_type_t type</dt> 
<dd>Holds the PKCS 11 object type, a <b>gnutls_pkcs11_obj_type_t</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return a human readable description of the PKCS11 object type <i>obj</i> . It will return &quot;Unknown&quot; for unknown types.</p> <h2>RETURNS</h2>
<p>human readable string labeling the PKCS11 object type <br/> <i>type</i> .</p> <h2>SINCE</h2>
<p>2.12.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
