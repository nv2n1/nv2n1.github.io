---

title: "gnutls_session_set_premaster(3)"
name: "gnutls_session_set_premaster"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_session_set_premaster/"
description: "gnutls_session_set_premaster – API function"
---

<p>gnutls_session_set_premaster – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_session_set_premaster(gnutls_session_t session, unsigned int entity, gnutls_protocol_t version, gnutls_kx_algorithm_t kx, gnutls_cipher_algorithm_t cipher, gnutls_mac_algorithm_t mac, gnutls_compression_method_t comp, const gnutls_datum_t * master, const gnutls_datum_t * session_id);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>unsigned int entity</dt> 
<dd>GNUTLS_SERVER or GNUTLS_CLIENT</dd> 
<dt>gnutls_protocol_t version</dt> 
<dd>the TLS protocol version</dd> 
<dt>gnutls_kx_algorithm_t kx</dt> 
<dd>the key exchange method</dd> 
<dt>gnutls_cipher_algorithm_t cipher</dt> 
<dd>the cipher</dd> 
<dt>gnutls_mac_algorithm_t mac</dt> 
<dd>the MAC algorithm</dd> 
<dt>gnutls_compression_method_t comp</dt> 
<dd>the compression method (ignored)</dd> 
<dt>const gnutls_datum_t * master</dt> 
<dd>the master key to use</dd> 
<dt>const gnutls_datum_t * session_id</dt> 
<dd>the session identifier</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function sets the premaster secret in a session. This is a function intended for exceptional uses. Do not use this function unless you are implementing a legacy protocol. Use <b>gnutls_session_set_data()</b> instead.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise an error code is returned.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
