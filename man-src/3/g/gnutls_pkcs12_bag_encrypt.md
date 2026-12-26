---

title: "gnutls_pkcs12_bag_encrypt(3)"
name: "gnutls_pkcs12_bag_encrypt"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pkcs12_bag_encrypt/"
description: "gnutls_pkcs12_bag_encrypt – API function"
---

<p>gnutls_pkcs12_bag_encrypt – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/pkcs12.h&gt;
int gnutls_pkcs12_bag_encrypt(gnutls_pkcs12_bag_t bag, const char * pass, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pkcs12_bag_t bag</dt> 
<dd>The bag</dd> 
<dt>const char * pass</dt> 
<dd>The password used for encryption, must be ASCII</dd> 
<dt>unsigned int flags</dt> 
<dd>should be one of <b>gnutls_pkcs_encrypt_flags_t</b> elements bitwise or'd</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will encrypt the given bag.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error code is returned.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
