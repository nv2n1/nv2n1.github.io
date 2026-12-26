---

title: "gnutls_pkcs12_bag_set_key_id(3)"
name: "gnutls_pkcs12_bag_set_key_id"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pkcs12_bag_set_key_id/"
description: "gnutls_pkcs12_bag_set_key_id – API function"
---

<p>gnutls_pkcs12_bag_set_key_id – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/pkcs12.h&gt;
int gnutls_pkcs12_bag_set_key_id(gnutls_pkcs12_bag_t bag, unsigned indx, const gnutls_datum_t * id);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pkcs12_bag_t bag</dt> 
<dd>The bag</dd> 
<dt>unsigned indx</dt> 
<dd>The bag's element to add the id</dd> 
<dt>const gnutls_datum_t * id</dt> 
<dd>the ID</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will add the given key ID, to the specified, by the index, bag element. The key ID will be encoded as a 'Local key identifier' bag attribute, which is usually used to distinguish the local private key and the certificate pair.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value. or a negative error code on error.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
