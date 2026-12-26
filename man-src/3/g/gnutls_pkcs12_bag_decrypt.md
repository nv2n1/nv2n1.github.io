---

title: "gnutls_pkcs12_bag_decrypt(3)"
name: "gnutls_pkcs12_bag_decrypt"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pkcs12_bag_decrypt/"
description: "gnutls_pkcs12_bag_decrypt – API function"
---

<p>gnutls_pkcs12_bag_decrypt – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/pkcs12.h&gt;
int gnutls_pkcs12_bag_decrypt(gnutls_pkcs12_bag_t bag, const char * pass);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pkcs12_bag_t bag</dt> 
<dd>The bag</dd> 
<dt>const char * pass</dt> 
<dd>The password used for encryption, must be ASCII.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will decrypt the given encrypted bag and return 0 on success.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error code is returned.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
