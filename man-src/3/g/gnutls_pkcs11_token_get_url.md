---

title: "gnutls_pkcs11_token_get_url(3)"
name: "gnutls_pkcs11_token_get_url"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pkcs11_token_get_url/"
description: "gnutls_pkcs11_token_get_url – API function"
---

<p>gnutls_pkcs11_token_get_url – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/pkcs11.h&gt;
int gnutls_pkcs11_token_get_url(unsigned int seq, gnutls_pkcs11_url_type_t detailed, char ** url);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>unsigned int seq</dt> 
<dd>sequence number starting from 0</dd> 
<dt>gnutls_pkcs11_url_type_t detailed</dt> 
<dd>non zero if a detailed URL is required</dd> 
<dt>char ** url</dt> 
<dd>will contain an allocated url</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return the URL for each token available in system. The url has to be released using <b>gnutls_free()</b></p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, <b>GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE</b> if the sequence number exceeds the available tokens, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>2.12.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
