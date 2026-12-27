---
title: "gnutls_psk_format_imported_identity(3)"
name: "gnutls_psk_format_imported_identity"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_psk_format_imported_identity/"
description: "gnutls_psk_format_imported_identity – API function"
---

<p>gnutls_psk_format_imported_identity – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_psk_format_imported_identity(const gnutls_datum_t * identity, const gnutls_datum_t * context, gnutls_protocol_t version, gnutls_digest_algorithm_t hash, gnutls_datum_t * imported_identity);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const gnutls_datum_t * identity</dt> 
<dd>external identity</dd> 
<dt>const gnutls_datum_t * context</dt> 
<dd>optional contextual information</dd> 
<dt>gnutls_protocol_t version</dt> 
<dd>protocol version to which the PSK is imported</dd> 
<dt>gnutls_digest_algorithm_t hash</dt> 
<dd>hash algorithm used for KDF</dd> 
<dt>gnutls_datum_t * imported_identity</dt> 
<dd>where the imported identity is stored</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This formats an external PSK identity <i>identity</i> into an imported form, described in RFC 9258 as ImportedIdentity.</p>
<p>Upon success, the data field of <i>imported_identity</i> is allocated using <b>gnutls_malloc()</b> and the caller must free the memory after use.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SUCCESS</b> (0) on success, otherwise a negative error code.</p> <h2>SINCE</h2>
<p>3.8.1</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
