---

title: "gnutls_dtls_cookie_send(3)"
name: "gnutls_dtls_cookie_send"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_dtls_cookie_send/"
description: "gnutls_dtls_cookie_send – API function"
---

<p>gnutls_dtls_cookie_send – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/dtls.h&gt;
int gnutls_dtls_cookie_send(gnutls_datum_t * key, void * client_data, size_t client_data_size, gnutls_dtls_prestate_st * prestate, gnutls_transport_ptr_t ptr, gnutls_push_func push_func);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_datum_t * key</dt> 
<dd>is a random key to be used at cookie generation</dd> 
<dt>void * client_data</dt> 
<dd>contains data identifying the client (i.e. address)</dd> 
<dt>size_t client_data_size</dt> 
<dd>The size of client's data</dd> 
<dt>gnutls_dtls_prestate_st * prestate</dt> 
<dd>The previous cookie returned by <b>gnutls_dtls_cookie_verify()</b></dd> 
<dt>gnutls_transport_ptr_t ptr</dt> 
<dd>A transport pointer to be used by <i>push_func</i></dd> 
<dt>gnutls_push_func push_func</dt> 
<dd>A function that will be used to reply</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function can be used to prevent denial of service attacks to a DTLS server by requiring the client to reply using a cookie sent by this function. That way it can be ensured that a client we allocated resources for (i.e. <b>gnutls_session_t</b>) is the one that the original incoming packet was originated from.</p>
<p>This function must be called at the first incoming packet, prior to allocating any resources and must be succeeded by <b>gnutls_dtls_cookie_verify()</b>.</p> <h2>RETURNS</h2>
<p>the number of bytes sent, or a negative error code.</p> <h2>SINCE</h2>
<p>3.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
