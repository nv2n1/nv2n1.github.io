---

title: "gnutls_credentials_get(3)"
name: "gnutls_credentials_get"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_credentials_get/"
description: "gnutls_credentials_get – API function"
---

<p>gnutls_credentials_get – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_credentials_get(gnutls_session_t session, gnutls_credentials_type_t type, void ** cred);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>gnutls_credentials_type_t type</dt> 
<dd>is the type of the credentials to return</dd> 
<dt>void ** cred</dt> 
<dd>will contain the credentials.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Returns the previously provided credentials structures.</p>
<p>For <b>GNUTLS_CRD_ANON</b>, <i>cred</i> will be <b>gnutls_anon_client_credentials_t</b> in case of a client. In case of a server it should be <b>gnutls_anon_server_credentials_t</b>.</p>
<p>For <b>GNUTLS_CRD_SRP</b>, <i>cred</i> will be <b>gnutls_srp_client_credentials_t</b> in case of a client, and <b>gnutls_srp_server_credentials_t</b>, in case of a server.</p>
<p>For <b>GNUTLS_CRD_PSK</b>, <i>cred</i> will be <b>gnutls_psk_client_credentials_t</b> in case of a client, and <b>gnutls_psk_server_credentials_t</b>, in case of a server.</p>
<p>For <b>GNUTLS_CRD_CERTIFICATE</b>, <i>cred</i> will be <b>gnutls_certificate_credentials_t</b>.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error code is returned.</p> <h2>SINCE</h2>
<p>3.3.3</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
