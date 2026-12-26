---

title: "gnutls_pkcs11_token_get_mechanism(3)"
name: "gnutls_pkcs11_token_get_mechanism"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pkcs11_token_get_mechanism/"
description: "gnutls_pkcs11_token_get_mechanism – API function"
---

<p>gnutls_pkcs11_token_get_mechanism – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/pkcs11.h&gt;
int gnutls_pkcs11_token_get_mechanism(const char * url, unsigned int idx, unsigned long * mechanism);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * url</dt> 
<dd>should contain a PKCS 11 URL</dd> 
<dt>unsigned int idx</dt> 
<dd>The index of the mechanism</dd> 
<dt>unsigned long * mechanism</dt> 
<dd>The PKCS <b>11</b> mechanism ID</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return the names of the supported mechanisms by the token. It should be called with an increasing index until it return GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SUCCESS</b> (0) on success or a negative error code on error.</p> <h2>SINCE</h2>
<p>2.12.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
