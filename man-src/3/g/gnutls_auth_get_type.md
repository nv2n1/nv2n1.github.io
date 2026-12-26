---

title: "gnutls_auth_get_type(3)"
name: "gnutls_auth_get_type"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_auth_get_type/"
description: "gnutls_auth_get_type – API function"
---

<p>gnutls_auth_get_type – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
gnutls_credentials_type_t gnutls_auth_get_type(gnutls_session_t session);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Returns type of credentials for the current authentication schema. The returned information is to be used to distinguish the function used to access authentication data.</p>
<p>Eg. for CERTIFICATE ciphersuites (key exchange algorithms: <b>GNUTLS_KX_RSA</b>, <b>GNUTLS_KX_DHE_RSA</b>), the same function are to be used to access the authentication data.</p>
<p>Note that on resumed sessions, this function returns the schema used in the original session authentication.</p> <h2>RETURNS</h2>
<p>The type of credentials for the current authentication schema, a <b>gnutls_credentials_type_t</b> type.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
