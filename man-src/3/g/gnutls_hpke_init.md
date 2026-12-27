---
title: "gnutls_hpke_init(3)"
name: "gnutls_hpke_init"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_hpke_init/"
description: "gnutls_hpke_init – API function"
---

<p>gnutls_hpke_init – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/hpke.h&gt;
int gnutls_hpke_init(gnutls_hpke_context_t * ctx, gnutls_hpke_mode_t mode, gnutls_hpke_role_t role, gnutls_hpke_kem_t kem, gnutls_hpke_kdf_t kdf, gnutls_hpke_aead_t aead);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_hpke_context_t * ctx</dt> 
<dd>A pointer to the HPKE context to initialize.</dd> 
<dt>gnutls_hpke_mode_t mode</dt> 
<dd>The HPKE mode to use (Base, PSK, Auth, or AuthPSK).</dd> 
<dt>gnutls_hpke_role_t role</dt> 
<dd>The role of the context (Sender or Receiver).</dd> 
<dt>gnutls_hpke_kem_t kem</dt> 
<dd>The KEM algorithm to use (e.g., DHKEM(X25519)).</dd> 
<dt>gnutls_hpke_kdf_t kdf</dt> 
<dd>The KDF algorithm to use (e.g., HKDF-SHA256).</dd> 
<dt>gnutls_hpke_aead_t aead</dt> 
<dd>The AEAD algorithm to use (e.g., AES-128-GCM).</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function initializes the HPKE context with the specified parameters. It allocates memory for the context and sets the initial values for the fields based on the provided parameters.</p>
<p>The context must be deinitialized using <b>gnutls_hpke_deinit()</b> when it is no longer needed to free any allocated resources and securely erase sensitive information.</p> <h2>RETURNS</h2>
<p>0 on success, or a negative error code on failure</p> <h2>SINCE</h2>
<p>3.8.13</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
