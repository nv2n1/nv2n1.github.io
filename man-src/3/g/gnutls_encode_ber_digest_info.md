---
title: "gnutls_encode_ber_digest_info(3)"
name: "gnutls_encode_ber_digest_info"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_encode_ber_digest_info/"
description: "gnutls_encode_ber_digest_info – API function"
---

<p>gnutls_encode_ber_digest_info – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/crypto.h&gt;
int gnutls_encode_ber_digest_info(gnutls_digest_algorithm_t hash, const gnutls_datum_t * digest, gnutls_datum_t * output);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_digest_algorithm_t hash</dt> 
<dd>the hash algorithm that was used to get the digest</dd> 
<dt>const gnutls_datum_t * digest</dt> 
<dd>must contain the digest data</dd> 
<dt>gnutls_datum_t * output</dt> 
<dd>will contain the allocated DigestInfo BER encoded data</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will encode the provided digest data, and its algorithm into an RSA PKCS<b>1</b> 1.5 DigestInfo structure.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise an error code is returned.</p> <h2>SINCE</h2>
<p>3.5.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
