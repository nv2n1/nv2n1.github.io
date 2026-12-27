---
title: "gnutls_srp_set_client_credentials_function(3)"
name: "gnutls_srp_set_client_credentials_function"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_srp_set_client_credentials_function/"
description: "gnutls_srp_set_client_credentials_function – API function"
---

<p>gnutls_srp_set_client_credentials_function – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
void gnutls_srp_set_client_credentials_function(gnutls_srp_client_credentials_t cred, gnutls_srp_client_credentials_function * func);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_srp_client_credentials_t cred</dt> 
<dd>is a <b>gnutls_srp_server_credentials_t</b> type.</dd> 
<dt>gnutls_srp_client_credentials_function * func</dt> 
<dd>is the callback function</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function can be used to set a callback to retrieve the username and password for client SRP authentication. The callback's function form is:</p>
<p>int (*callback)(gnutls_session_t, char** username, char**password);</p>
<p>The <i>username</i> and <i>password</i> must be allocated using <b>gnutls_malloc()</b>.</p>
<p>The <i>username</i> should be an ASCII string or UTF-8 string. In case of a UTF-8 string it is recommended to be following the PRECIS framework for usernames (rfc8265). The password can be in ASCII format, or normalized using <b>gnutls_utf8_password_normalize()</b>.</p>
<p>The callback function will be called once per handshake before the initial hello message is sent.</p>
<p>The callback should not return a negative error code the second time called, since the handshake procedure will be aborted.</p>
<p>The callback function should return 0 on success. -1 indicates an error.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
