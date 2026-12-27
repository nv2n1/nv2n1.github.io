---
title: "gnutls_session_supplemental_register(3)"
name: "gnutls_session_supplemental_register"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_session_supplemental_register/"
description: "gnutls_session_supplemental_register – API function"
---

<p>gnutls_session_supplemental_register – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_session_supplemental_register(gnutls_session_t session, const char * name, gnutls_supplemental_data_format_type_t type, gnutls_supp_recv_func recv_func, gnutls_supp_send_func send_func, unsigned flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>the session for which this will be registered</dd> 
<dt>const char * name</dt> 
<dd>the name of the supplemental data to register</dd> 
<dt>gnutls_supplemental_data_format_type_t type</dt> 
<dd>the type of the supplemental data format</dd> 
<dt>gnutls_supp_recv_func recv_func</dt> 
<dd>the function to receive the data</dd> 
<dt>gnutls_supp_send_func send_func</dt> 
<dd>the function to send the data</dd> 
<dt>unsigned flags</dt> 
<dd>must be zero</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will register a new supplemental data type (rfc4680). The registered supplemental functions will be used for that specific session. The provided <i>type</i> must be an unassigned type in <b>gnutls_supplemental_data_format_type_t</b>.</p>
<p>If the type is already registered or handled by GnuTLS internally <b>GNUTLS_E_ALREADY_REGISTERED</b> will be returned.</p>
<p>As supplemental data are not defined under TLS 1.3, this function will disable TLS 1.3 support for the given session.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SUCCESS</b> on success, otherwise a negative error code.</p> <h2>SINCE</h2>
<p>3.5.5</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
