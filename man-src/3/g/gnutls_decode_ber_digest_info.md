---
title: "gnutls_decode_ber_digest_info(3)"
name: "gnutls_decode_ber_digest_info"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_decode_ber_digest_info/"
description: "gnutls_decode_ber_digest_info – API function"
---

<p>gnutls_decode_ber_digest_info – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/crypto.h&gt;
int gnutls_decode_ber_digest_info(const gnutls_datum_t * info, gnutls_digest_algorithm_t * hash, unsigned char * digest, unsigned int * digest_size);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const gnutls_datum_t * info</dt> 
<dd>an RSA BER encoded DigestInfo structure</dd> 
<dt>gnutls_digest_algorithm_t * hash</dt> 
<dd>will contain the hash algorithm of the structure</dd> 
<dt>unsigned char * digest</dt> 
<dd>will contain the hash output of the structure</dd> 
<dt>unsigned int * digest_size</dt> 
<dd>will contain the hash size of the structure; initially must hold the maximum size of <i>digest</i></dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will parse an RSA PKCS<b>1</b> 1.5 DigestInfo structure and report the hash algorithm used as well as the digest data.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise an error code is returned.</p> <h2>SINCE</h2>
<p>3.5.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
