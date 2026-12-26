---

title: "gnutls_ocsp_status_request_enable_client(3)"
name: "gnutls_ocsp_status_request_enable_client"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_ocsp_status_request_enable_client/"
description: "gnutls_ocsp_status_request_enable_client – API function"
---

<p>gnutls_ocsp_status_request_enable_client – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_ocsp_status_request_enable_client(gnutls_session_t session, gnutls_datum_t * responder_id, size_t responder_id_size, gnutls_datum_t * extensions);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>gnutls_datum_t * responder_id</dt> 
<dd>ignored, must be <b>NULL</b></dd> 
<dt>size_t responder_id_size</dt> 
<dd>ignored, must be zero</dd> 
<dt>gnutls_datum_t * extensions</dt> 
<dd>ignored, must be <b>NULL</b></dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function is to be used by clients to request OCSP response from the server, using the &quot;status_request&quot; TLS extension. Only OCSP status type is supported.</p>
<p>Previous versions of GnuTLS supported setting <i>responder_id</i> and <br/> <i>extensions</i> fields, but due to the difficult semantics of the parameter usage, and other issues, this support was removed since 3.6.0 and these parameters must be set to <b>NULL</b>.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error code is returned.</p> <h2>SINCE</h2>
<p>3.1.3</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
