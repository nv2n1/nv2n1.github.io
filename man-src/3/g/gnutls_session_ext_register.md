---
title: "gnutls_session_ext_register(3)"
name: "gnutls_session_ext_register"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_session_ext_register/"
description: "gnutls_session_ext_register – API function"
---

<p>gnutls_session_ext_register – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_session_ext_register(gnutls_session_t session, const char * name, int id, gnutls_ext_parse_type_t parse_point, gnutls_ext_recv_func recv_func, gnutls_ext_send_func send_func, gnutls_ext_deinit_data_func deinit_func, gnutls_ext_pack_func pack_func, gnutls_ext_unpack_func unpack_func, unsigned flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>the session for which this extension will be set</dd> 
<dt>const char * name</dt> 
<dd>the name of the extension to register</dd> 
<dt>int id</dt> 
<dd>the numeric id of the extension</dd> 
<dt>gnutls_ext_parse_type_t parse_point</dt> 
<dd>the parse type of the extension (see gnutls_ext_parse_type_t)</dd> 
<dt>gnutls_ext_recv_func recv_func</dt> 
<dd>a function to receive the data</dd> 
<dt>gnutls_ext_send_func send_func</dt> 
<dd>a function to send the data</dd> 
<dt>gnutls_ext_deinit_data_func deinit_func</dt> 
<dd>a function deinitialize any private data</dd> 
<dt>gnutls_ext_pack_func pack_func</dt> 
<dd>a function which serializes the extension's private data (used on session packing for resumption)</dd> 
<dt>gnutls_ext_unpack_func unpack_func</dt> 
<dd>a function which will deserialize the extension's private data</dd> 
<dt>unsigned flags</dt> 
<dd>must be zero or flags from <b>gnutls_ext_flags_t</b></dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will register a new extension type. The extension will be only usable within the registered session. If the extension type is already registered then <b>GNUTLS_E_ALREADY_REGISTERED</b> will be returned, unless the flag <b>GNUTLS_EXT_FLAG_OVERRIDE_INTERNAL</b> is specified. The latter flag when specified can be used to override certain extensions introduced after 3.6.0. It is expected to be used by applications which handle custom extensions that are not currently supported in GnuTLS, but direct support for them may be added in the future.</p>
<p>Each registered extension can store temporary data into the gnutls_session_t structure using <b>gnutls_ext_set_data()</b>, and they can be retrieved using <b>gnutls_ext_get_data()</b>.</p>
<p>The validity of the extension registered can be given by the appropriate flags of <b>gnutls_ext_flags_t</b>. If no validity is given, then the registered extension will be valid for client and TLS1.2 server hello (or encrypted extensions for TLS1.3).</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SUCCESS</b> on success, otherwise a negative error code.</p> <h2>SINCE</h2>
<p>3.5.5</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
