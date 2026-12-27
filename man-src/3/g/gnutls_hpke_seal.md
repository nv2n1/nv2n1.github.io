---
title: "gnutls_hpke_seal(3)"
name: "gnutls_hpke_seal"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_hpke_seal/"
description: "gnutls_hpke_seal – API function"
---

<p>gnutls_hpke_seal – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/hpke.h&gt;
int gnutls_hpke_seal(gnutls_hpke_context_t ctx, const gnutls_datum_t * aad, const gnutls_datum_t * plaintext, gnutls_datum_t * ciphertext);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_hpke_context_t ctx</dt> 
<dd>The HPKE context to use for sealing.</dd> 
<dt>const gnutls_datum_t * aad</dt> 
<dd>The associated data (AAD) to be authenticated but not encrypted.</dd> 
<dt>const gnutls_datum_t * plaintext</dt> 
<dd>The plaintext data to be encrypted and authenticated.</dd> 
<dt>gnutls_datum_t * ciphertext</dt> 
<dd>A pointer to a gnutls_datum_t structure where the resulting ciphertext will be stored.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function performs the sealing operation of HPKE. It encrypts the plaintext and computes an authentication tag using the AEAD algorithm specified in the HPKE context. The resulting ciphertext includes both the encrypted plaintext and the authentication tag.</p>
<p>This function can be used multiple times with the same HPKE context, but the encapsulation function (<b>gnutls_hpke_encap()</b>) must be called once before the first call to this function to set up the necessary keys and nonces in the context. Each call to this function will increment the sequence number in the context, which is used to derive unique nonces for each encryption operation.</p>
<p>The function will allocate memory for the <i>ciphertext</i> , and the caller is responsible for freeing this memory using <b>gnutls_free()</b> when it is no longer needed.</p> <h2>RETURNS</h2>
<p>0 on success, or a negative error code on failure</p> <h2>SINCE</h2>
<p>3.8.13</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
