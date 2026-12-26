---

title: "gnutls_server_name_set(3)"
name: "gnutls_server_name_set"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_server_name_set/"
description: "gnutls_server_name_set – API function"
---

<p>gnutls_server_name_set – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_server_name_set(gnutls_session_t session, gnutls_server_name_type_t type, const void * name, size_t name_length);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>gnutls_server_name_type_t type</dt> 
<dd>specifies the indicator type</dd> 
<dt>const void * name</dt> 
<dd>is a string that contains the server name.</dd> 
<dt>size_t name_length</dt> 
<dd>holds the length of name excluding the terminating null byte</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function is to be used by clients that want to inform (via a TLS extension mechanism) the server of the name they connected to. This should be used by clients that connect to servers that do virtual hosting.</p>
<p>The value of <i>name</i> depends on the <i>type</i> type. In case of <b>GNUTLS_NAME_DNS</b>, a UTF-8 null-terminated domain name string, without the trailing dot, is expected.</p>
<p>IPv4 or IPv6 addresses are not permitted to be set by this function. If the function is called with a name of <i>name_length</i> zero it will clear all server names set.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error code is returned.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
