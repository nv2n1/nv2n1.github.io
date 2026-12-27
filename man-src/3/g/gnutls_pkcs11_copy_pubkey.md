---
title: "gnutls_pkcs11_copy_pubkey(3)"
name: "gnutls_pkcs11_copy_pubkey"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pkcs11_copy_pubkey/"
description: "gnutls_pkcs11_copy_pubkey – API function"
---

<p>gnutls_pkcs11_copy_pubkey – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/pkcs11.h&gt;
int gnutls_pkcs11_copy_pubkey(const char * token_url, gnutls_pubkey_t pubkey, const char * label, const gnutls_datum_t * cid, unsigned int key_usage, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * token_url</dt> 
<dd>A PKCS <b>11</b> URL specifying a token</dd> 
<dt>gnutls_pubkey_t pubkey</dt> 
<dd>The public key to copy</dd> 
<dt>const char * label</dt> 
<dd>The name to be used for the stored data</dd> 
<dt>const gnutls_datum_t * cid</dt> 
<dd>The CKA_ID to set for the object -if NULL, the ID will be derived from the public key</dd> 
<dt>unsigned int key_usage</dt> 
<dd>One of GNUTLS_KEY_*</dd> 
<dt>unsigned int flags</dt> 
<dd>One of GNUTLS_PKCS11_OBJ_FLAG_*</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will copy a public key object into a PKCS <b>11</b> token specified by a URL. Valid flags to mark the key: <b>GNUTLS_PKCS11_OBJ_FLAG_MARK_TRUSTED</b>, <b>GNUTLS_PKCS11_OBJ_FLAG_MARK_PRIVATE</b>, <b>GNUTLS_PKCS11_OBJ_FLAG_MARK_CA</b>, <b>GNUTLS_PKCS11_OBJ_FLAG_MARK_ALWAYS_AUTH</b>.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.4.6</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
