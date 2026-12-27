---
title: "gnutls_srp_set_server_credentials_file(3)"
name: "gnutls_srp_set_server_credentials_file"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_srp_set_server_credentials_file/"
description: "gnutls_srp_set_server_credentials_file – API function"
---

<p>gnutls_srp_set_server_credentials_file – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_srp_set_server_credentials_file(gnutls_srp_server_credentials_t res, const char * password_file, const char * password_conf_file);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_srp_server_credentials_t res</dt> 
<dd>is a <b>gnutls_srp_server_credentials_t</b> type.</dd> 
<dt>const char * password_file</dt> 
<dd>is the SRP password file (tpasswd)</dd> 
<dt>const char * password_conf_file</dt> 
<dd>is the SRP password conf file (tpasswd.conf)</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function sets the password files, in a <b>gnutls_srp_server_credentials_t</b> type. Those password files hold usernames and verifiers and will be used for SRP authentication.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, or an error code.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
