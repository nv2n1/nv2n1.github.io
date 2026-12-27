---
title: "gnutls_hkdf_expand(3)"
name: "gnutls_hkdf_expand"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_hkdf_expand/"
description: "gnutls_hkdf_expand – API function"
---

<p>gnutls_hkdf_expand – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/crypto.h&gt;
int gnutls_hkdf_expand(gnutls_mac_algorithm_t mac, const gnutls_datum_t * key, const gnutls_datum_t * info, void * output, size_t length);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_mac_algorithm_t mac</dt> 
<dd>the mac algorithm used internally</dd> 
<dt>const gnutls_datum_t * key</dt> 
<dd>the pseudorandom key created with HKDF-Extract</dd> 
<dt>const gnutls_datum_t * info</dt> 
<dd>the optional informational data</dd> 
<dt>void * output</dt> 
<dd>the output value of the expand operation</dd> 
<dt>size_t length</dt> 
<dd>the desired length of the output key</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will derive a variable length keying material from the pseudorandom key using the HKDF-Expand function as defined in RFC 5869.</p> <h2>RETURNS</h2>
<p>Zero or a negative error code on error.</p> <h2>SINCE</h2>
<p>3.6.13</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
