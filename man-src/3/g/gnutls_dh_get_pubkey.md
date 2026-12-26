---

title: "gnutls_dh_get_pubkey(3)"
name: "gnutls_dh_get_pubkey"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_dh_get_pubkey/"
description: "gnutls_dh_get_pubkey – API function"
---

<p>gnutls_dh_get_pubkey – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_dh_get_pubkey(gnutls_session_t session, gnutls_datum_t * raw_key);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a gnutls session</dd> 
<dt>gnutls_datum_t * raw_key</dt> 
<dd>will hold the public key.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return the peer's public key used in the last Diffie-Hellman key exchange. This function should be used for both anonymous and ephemeral Diffie-Hellman. The output parameters must be freed with <b>gnutls_free()</b>.</p>
<p>Note, that public key is exported as non-negative integer and may include a leading zero byte.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise an error code is returned.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
