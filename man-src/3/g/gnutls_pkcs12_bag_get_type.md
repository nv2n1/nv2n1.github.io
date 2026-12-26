---

title: "gnutls_pkcs12_bag_get_type(3)"
name: "gnutls_pkcs12_bag_get_type"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pkcs12_bag_get_type/"
description: "gnutls_pkcs12_bag_get_type – API function"
---

<p>gnutls_pkcs12_bag_get_type – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/pkcs12.h&gt;
int gnutls_pkcs12_bag_get_type(gnutls_pkcs12_bag_t bag, unsigned indx);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pkcs12_bag_t bag</dt> 
<dd>The bag</dd> 
<dt>unsigned indx</dt> 
<dd>The element of the bag to get the type</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return the bag's type.</p> <h2>RETURNS</h2>
<p>On error a negative error value or one of the <b>gnutls_pkcs12_bag_type_t</b> enumerations.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
