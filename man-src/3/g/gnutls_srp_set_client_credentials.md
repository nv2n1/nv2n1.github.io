---
title: "gnutls_srp_set_client_credentials(3)"
name: "gnutls_srp_set_client_credentials"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_srp_set_client_credentials/"
description: "gnutls_srp_set_client_credentials – API function"
---

<p>gnutls_srp_set_client_credentials – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_srp_set_client_credentials(gnutls_srp_client_credentials_t res, const char * username, const char * password);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_srp_client_credentials_t res</dt> 
<dd>is a <b>gnutls_srp_client_credentials_t</b> type.</dd> 
<dt>const char * username</dt> 
<dd>is the user's userid</dd> 
<dt>const char * password</dt> 
<dd>is the user's password</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function sets the username and password, in a <b>gnutls_srp_client_credentials_t</b> type. Those will be used in SRP authentication. <i>username</i> should be an ASCII string or UTF-8 string. In case of a UTF-8 string it is recommended to be following the PRECIS framework for usernames (rfc8265). The password can be in ASCII format, or normalized using <b>gnutls_utf8_password_normalize()</b>.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, or an error code.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
