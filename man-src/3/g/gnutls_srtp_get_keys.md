---

title: "gnutls_srtp_get_keys(3)"
name: "gnutls_srtp_get_keys"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_srtp_get_keys/"
description: "gnutls_srtp_get_keys – API function"
---

<p>gnutls_srtp_get_keys – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_srtp_get_keys(gnutls_session_t session, void * key_material, unsigned int key_material_size, gnutls_datum_t * client_key, gnutls_datum_t * client_salt, gnutls_datum_t * server_key, gnutls_datum_t * server_salt);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>void * key_material</dt> 
<dd>Space to hold the generated key material</dd> 
<dt>unsigned int key_material_size</dt> 
<dd>The maximum size of the key material</dd> 
<dt>gnutls_datum_t * client_key</dt> 
<dd>The master client write key, pointing inside the key material</dd> 
<dt>gnutls_datum_t * client_salt</dt> 
<dd>The master client write salt, pointing inside the key material</dd> 
<dt>gnutls_datum_t * server_key</dt> 
<dd>The master server write key, pointing inside the key material</dd> 
<dt>gnutls_datum_t * server_salt</dt> 
<dd>The master server write salt, pointing inside the key material</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This is a helper function to generate the keying material for SRTP. It requires the space of the key material to be pre-allocated (should be at least 2x the maximum key size and salt size). The <i>client_key</i> , <i>client_salt</i> , <i>server_key</i> and <i>server_salt</i> are convenience datums that point inside the key material. They may be <b>NULL</b>.</p> <h2>RETURNS</h2>
<p>On success the size of the key material is returned, otherwise, <b>GNUTLS_E_SHORT_MEMORY_BUFFER</b> if the buffer given is not sufficient, or a negative error code.</p>
<p>Since 3.1.4</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
