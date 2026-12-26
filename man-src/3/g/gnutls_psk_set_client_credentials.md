---

title: "gnutls_psk_set_client_credentials(3)"
name: "gnutls_psk_set_client_credentials"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_psk_set_client_credentials/"
description: "gnutls_psk_set_client_credentials – API function"
---

<p>gnutls_psk_set_client_credentials – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_psk_set_client_credentials(gnutls_psk_client_credentials_t res, const char * username, const gnutls_datum_t * key, gnutls_psk_key_flags flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_psk_client_credentials_t res</dt> 
<dd>is a <b>gnutls_psk_client_credentials_t</b> type.</dd> 
<dt>const char * username</dt> 
<dd>is the user's zero-terminated userid</dd> 
<dt>const gnutls_datum_t * key</dt> 
<dd>is the user's key</dd> 
<dt>gnutls_psk_key_flags flags</dt> 
<dd>indicate the format of the key, either <b>GNUTLS_PSK_KEY_RAW</b> or <b>GNUTLS_PSK_KEY_HEX</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function sets the username and password, in a gnutls_psk_client_credentials_t type. Those will be used in PSK authentication. <i>username</i> should be an ASCII string or UTF-8 string. In case of a UTF-8 string it is recommended to be following the PRECIS framework for usernames (rfc8265). The key can be either in raw byte format or in Hex format (without the 0x prefix).</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise an error code is returned.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
