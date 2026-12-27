---
title: "gnutls_psk_set_client_credentials2(3)"
name: "gnutls_psk_set_client_credentials2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_psk_set_client_credentials2/"
description: "gnutls_psk_set_client_credentials2 – API function"
---

<p>gnutls_psk_set_client_credentials2 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_psk_set_client_credentials2(gnutls_psk_client_credentials_t res, const gnutls_datum_t * username, const gnutls_datum_t * key, gnutls_psk_key_flags flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_psk_client_credentials_t res</dt> 
<dd>is a <b>gnutls_psk_client_credentials_t</b> type.</dd> 
<dt>const gnutls_datum_t * username</dt> 
<dd>is the userid</dd> 
<dt>const gnutls_datum_t * key</dt> 
<dd>is the user's key</dd> 
<dt>gnutls_psk_key_flags flags</dt> 
<dd>indicate the format of the key, either <b>GNUTLS_PSK_KEY_RAW</b> or <b>GNUTLS_PSK_KEY_HEX</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function is identical to <b>gnutls_psk_set_client_credentials()</b>, except that it allows a non-null-terminated username to be introduced.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise an error code is returned.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
