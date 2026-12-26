---

title: "gnutls_x509_crt_get_preferred_hash_algorithm(3)"
name: "gnutls_x509_crt_get_preferred_hash_algorithm"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crt_get_preferred_hash_algorithm/"
description: "gnutls_x509_crt_get_preferred_hash_algorithm – API function"
---

<p>gnutls_x509_crt_get_preferred_hash_algorithm – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/compat.h&gt;
int gnutls_x509_crt_get_preferred_hash_algorithm(gnutls_x509_crt_t crt, gnutls_digest_algorithm_t * hash, unsigned int * mand);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crt_t crt</dt> 
<dd>Holds the certificate</dd> 
<dt>gnutls_digest_algorithm_t * hash</dt> 
<dd>The result of the call with the hash algorithm used for signature</dd> 
<dt>unsigned int * mand</dt> 
<dd>If non-zero it means that the algorithm MUST use this hash. May be <b>NULL</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will read the certificate and return the appropriate digest algorithm to use for signing with this certificate. Some certificates (i.e. DSA might not be able to sign without the preferred algorithm).</p> <h2>DEPRECATED</h2>
<p>Please use <b>gnutls_pubkey_get_preferred_hash_algorithm()</b>.</p> <h2>RETURNS</h2>
<p>the 0 if the hash algorithm is found. A negative error code is returned on error.</p> <h2>SINCE</h2>
<p>2.12.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
