---
title: "gnutls_psk_set_client_credentials_function3(3)"
name: "gnutls_psk_set_client_credentials_function3"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_psk_set_client_credentials_function3/"
description: "gnutls_psk_set_client_credentials_function3 – API function"
---

<p>gnutls_psk_set_client_credentials_function3 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
void gnutls_psk_set_client_credentials_function3(gnutls_psk_client_credentials_t cred, gnutls_psk_client_credentials_function3 * func);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_psk_client_credentials_t cred</dt> 
<dd>is a <b>gnutls_psk_server_credentials_t</b> type.</dd> 
<dt>gnutls_psk_client_credentials_function3 * func</dt> 
<dd>is the callback function</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function can be used to set a callback to retrieve the username and password for client PSK authentication. The callback's function form is: int (*callback)(gnutls_session_t, gnutls_datum_t* username, gnutls_datum_t* key, gnutls_datum_t* context, gnutls_psk_key_flags *flags);</p>
<p>This callback function has the same semantics as that of <b>gnutls_psk_set_client_credentials_function2()</b>, but it returns flags associated with the key. The callback may import external PSK using the method described in RFC 9258 by using <b>gnutls_psk_format_imported_identity()</b>.</p>
<p>The data field of <i>username</i> , <i>key</i> , and <i>context</i> must be allocated using <b>gnutls_malloc()</b>. The <i>username</i> should be an ASCII string or UTF-8 string. In case of a UTF-8 string it is recommended to be following the PRECIS framework for usernames (rfc8265).</p>
<p>The callback function will be called once per handshake.</p>
<p>The callback function should return 0 on success. -1 indicates an error.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
