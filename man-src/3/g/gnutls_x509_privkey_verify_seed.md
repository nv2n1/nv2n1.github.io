---
title: "gnutls_x509_privkey_verify_seed(3)"
name: "gnutls_x509_privkey_verify_seed"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_privkey_verify_seed/"
description: "gnutls_x509_privkey_verify_seed – API function"
---

<p>gnutls_x509_privkey_verify_seed – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_privkey_verify_seed(gnutls_x509_privkey_t key, gnutls_digest_algorithm_t digest, const void * seed, size_t seed_size);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_privkey_t key</dt> 
<dd>should contain a <b>gnutls_x509_privkey_t</b> type</dd> 
<dt>gnutls_digest_algorithm_t digest</dt> 
<dd>it contains the digest algorithm used for key generation (if applicable)</dd> 
<dt>const void * seed</dt> 
<dd>the seed of the key to be checked with</dd> 
<dt>size_t seed_size</dt> 
<dd>holds the size of <i>seed</i></dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will verify that the given private key was generated from the provided seed. If <i>seed</i> is <b>NULL</b> then the seed stored in the <i>key</i> 's structure will be used for verification.</p> <h2>RETURNS</h2>
<p>In case of a verification failure <b>GNUTLS_E_PRIVKEY_VERIFICATION_ERROR</b> is returned, and zero or positive code on success.</p> <h2>SINCE</h2>
<p>3.5.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
