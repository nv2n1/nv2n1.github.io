---
title: "gnutls_pkcs12_bag_set_privkey(3)"
name: "gnutls_pkcs12_bag_set_privkey"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pkcs12_bag_set_privkey/"
description: "gnutls_pkcs12_bag_set_privkey – API function"
---

<p>gnutls_pkcs12_bag_set_privkey – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/pkcs12.h&gt;
int gnutls_pkcs12_bag_set_privkey(gnutls_pkcs12_bag_t bag, gnutls_x509_privkey_t privkey, const char * password, unsigned flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pkcs12_bag_t bag</dt> 
<dd>The bag</dd> 
<dt>gnutls_x509_privkey_t privkey</dt> 
<dd>the private key to be copied.</dd> 
<dt>const char * password</dt> 
<dd>the password to protect the key with (may be <b>NULL</b>)</dd> 
<dt>unsigned flags</dt> 
<dd>should be one of <b>gnutls_pkcs_encrypt_flags_t</b> elements bitwise or'd</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will insert the given private key into the bag. This is just a wrapper over <b>gnutls_pkcs12_bag_set_data()</b>.</p> <h2>RETURNS</h2>
<p>the index of the added bag on success, or a negative value on failure.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
