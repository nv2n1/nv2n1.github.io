---

title: "gnutls_dtls_cookie_verify(3)"
name: "gnutls_dtls_cookie_verify"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_dtls_cookie_verify/"
description: "gnutls_dtls_cookie_verify – API function"
---

<p>gnutls_dtls_cookie_verify – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/dtls.h&gt;
int gnutls_dtls_cookie_verify(gnutls_datum_t * key, void * client_data, size_t client_data_size, void * _msg, size_t msg_size, gnutls_dtls_prestate_st * prestate);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_datum_t * key</dt> 
<dd>is a random key to be used at cookie generation</dd> 
<dt>void * client_data</dt> 
<dd>contains data identifying the client (i.e. address)</dd> 
<dt>size_t client_data_size</dt> 
<dd>The size of client's data</dd> 
<dt>void * _msg</dt> 
<dd>An incoming message that initiates a connection.</dd> 
<dt>size_t msg_size</dt> 
<dd>The size of the message.</dd> 
<dt>gnutls_dtls_prestate_st * prestate</dt> 
<dd>The cookie of this client.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will verify the received message for a valid cookie. If a valid cookie is returned then it should be associated with the session using <b>gnutls_dtls_prestate_set()</b>;</p>
<p>This function must be called after <b>gnutls_dtls_cookie_send()</b>.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SUCCESS</b> (0) on success, or a negative error code.</p> <h2>SINCE</h2>
<p>3.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
