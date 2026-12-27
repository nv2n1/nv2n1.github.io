---
title: "gnutls_hpke_encap(3)"
name: "gnutls_hpke_encap"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_hpke_encap/"
description: "gnutls_hpke_encap – API function"
---

<p>gnutls_hpke_encap – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/hpke.h&gt;
int gnutls_hpke_encap(gnutls_hpke_context_t ctx, const gnutls_datum_t * info, gnutls_datum_t * enc, const gnutls_pubkey_t receiver_pubkey, const gnutls_privkey_t sender_privkey, const gnutls_datum_t * psk, const gnutls_datum_t * psk_id);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_hpke_context_t ctx</dt> 
<dd>The HPKE context to use for encapsulation.</dd> 
<dt>const gnutls_datum_t * info</dt> 
<dd>The application-specific information to be included in the key schedule (optional).</dd> 
<dt>gnutls_datum_t * enc</dt> 
<dd>A pointer to a gnutls_datum_t structure where the encapsulated key will be stored.</dd> 
<dt>const gnutls_pubkey_t receiver_pubkey</dt> 
<dd>The receiver's public key to use for encapsulation.</dd> 
<dt>const gnutls_privkey_t sender_privkey</dt> 
<dd>The sender's private key needed for AuthEncap operation (optional).</dd> 
<dt>const gnutls_datum_t * psk</dt> 
<dd>The pre-shared key (optional).</dd> 
<dt>const gnutls_datum_t * psk_id</dt> 
<dd>The pre-shared key identifier (optional).</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function performs the encapsulation operation of HPKE. It generates an encapsulated key ( <i>enc</i> ) that can be sent to the receiver, who can then use it to derive the shared secret.</p>
<p>The function checks that the context is properly initialized and that the provided parameters are valid. It also checks that the context is in the correct role (<b>GNUTLS_HPKE_ROLE_SENDER</b>) for encapsulation.</p>
<p>This function must be used once per HPKE context and before any calls to <b>gnutls_hpke_seal()</b>.</p>
<p>The function will allocate memory for <i>enc</i> , and the caller is responsible for freeing this memory using <b>gnutls_free()</b> when it is no longer needed.</p>
<p> <br/> <i>receiver_pubkey</i> must be a valid public key that is compatible with the KEM algorithm specified in the HPKE context.</p>
<p>For <b>GNUTLS_HPKE_MODE_AUTH</b> or <b>GNUTLS_HPKE_MODE_AUTH_PSK</b>, <br/> <i>sender_privkey</i> must be a valid private key that can be used for authentication. For <b>GNUTLS_HPKE_MODE_PSK</b> or <b>GNUTLS_HPKE_MODE_AUTH_PSK</b>, a pre-shared key ( <i>psk</i> ) and its identifier ( <i>psk_id</i> ) must be supplied.</p> <h2>RETURNS</h2>
<p>0 on success, or a negative error code on failure</p> <h2>SINCE</h2>
<p>3.8.13</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
