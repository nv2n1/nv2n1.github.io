---
title: "gnutls_pkcs11_token_get_ptr(3)"
name: "gnutls_pkcs11_token_get_ptr"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pkcs11_token_get_ptr/"
description: "gnutls_pkcs11_token_get_ptr – API function"
---

<p>gnutls_pkcs11_token_get_ptr – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/pkcs11.h&gt;
int gnutls_pkcs11_token_get_ptr(const char * url, void ** ptr, unsigned long * slot_id, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * url</dt> 
<dd>should contain a PKCS<b>11</b> URL identifying a token</dd> 
<dt>void ** ptr</dt> 
<dd>will contain the CK_FUNCTION_LIST_PTR pointer</dd> 
<dt>unsigned long * slot_id</dt> 
<dd>will contain the slot_id (may be <b>NULL</b>)</dd> 
<dt>unsigned int flags</dt> 
<dd>should be zero</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return the function pointer of the specified token by the URL. The returned pointers are valid until gnutls is deinitialized, c.f. <b>_global_deinit()</b>.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SUCCESS</b> (0) on success or a negative error code on error.</p> <h2>SINCE</h2>
<p>3.6.3</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
