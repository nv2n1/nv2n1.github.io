---

title: "gnutls_init(3)"
name: "gnutls_init"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_init/"
description: "gnutls_init – API function"
---

<p>gnutls_init – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_init(gnutls_session_t * session, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t * session</dt> 
<dd>is a pointer to a <b>gnutls_session_t</b> type.</dd> 
<dt>unsigned int flags</dt> 
<dd>indicate if this session is to be used for server or client.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function initializes the provided session. Every session must be initialized before use, and after successful initialization and use must be deinitialized by calling <b>gnutls_deinit()</b>.</p>
<p> <br/> <i>flags</i> can be any combination of flags from <b>gnutls_init_flags_t</b>.</p>
<p>Note that since version 3.1.2 this function enables some common TLS extensions such as session tickets and OCSP certificate status request in client side by default. To prevent that use the <b>GNUTLS_NO_DEFAULT_EXTENSIONS</b> flag.</p>
<p>Note that it is never mandatory to use <b>gnutls_deinit()</b> after this function fails. Since gnutls 3.8.0, it is safe to unconditionally use <b>gnutls_deinit()</b> even after failure regardless of whether the memory was initialized prior to <b>gnutls_init()</b>; however, clients wanting to be portable to older versions of the library should either skip deinitialization on failure, or pre-initialize the memory passed in to <b>gnutls_init()</b> to all zeroes via <b>memset()</b> or similar.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SUCCESS</b> on success, or an error code.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
