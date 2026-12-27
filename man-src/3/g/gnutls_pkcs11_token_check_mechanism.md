---
title: "gnutls_pkcs11_token_check_mechanism(3)"
name: "gnutls_pkcs11_token_check_mechanism"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pkcs11_token_check_mechanism/"
description: "gnutls_pkcs11_token_check_mechanism – API function"
---

<p>gnutls_pkcs11_token_check_mechanism – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/pkcs11.h&gt;
unsigned gnutls_pkcs11_token_check_mechanism(const char * url, unsigned long mechanism, void * ptr, unsigned psize, unsigned flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * url</dt> 
<dd>should contain a PKCS 11 URL</dd> 
<dt>unsigned long mechanism</dt> 
<dd>The PKCS <b>11</b> mechanism ID</dd> 
<dt>void * ptr</dt> 
<dd>if set it should point to a CK_MECHANISM_INFO struct</dd> 
<dt>unsigned psize</dt> 
<dd>the size of CK_MECHANISM_INFO struct (for safety)</dd> 
<dt>unsigned flags</dt> 
<dd>must be zero</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return whether a mechanism is supported by the given token. If the mechanism is supported and <br/> <i>ptr</i> is set, it will be updated with the token information.</p> <h2>RETURNS</h2>
<p>Non-zero if the mechanism is supported or zero otherwise.</p> <h2>SINCE</h2>
<p>3.6.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
