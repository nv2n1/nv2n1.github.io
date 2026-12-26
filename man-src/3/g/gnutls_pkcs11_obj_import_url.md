---

title: "gnutls_pkcs11_obj_import_url(3)"
name: "gnutls_pkcs11_obj_import_url"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pkcs11_obj_import_url/"
description: "gnutls_pkcs11_obj_import_url – API function"
---

<p>gnutls_pkcs11_obj_import_url – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/pkcs11.h&gt;
int gnutls_pkcs11_obj_import_url(gnutls_pkcs11_obj_t obj, const char * url, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pkcs11_obj_t obj</dt> 
<dd>The structure to store the object</dd> 
<dt>const char * url</dt> 
<dd>a PKCS 11 url identifying the key</dd> 
<dt>unsigned int flags</dt> 
<dd>Or sequence of GNUTLS_PKCS11_OBJ_* flags</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will &quot;import&quot; a PKCS 11 URL identifying an object (e.g. certificate) to the <b>gnutls_pkcs11_obj_t</b> type. This does not involve any parsing (such as X.509 or OpenPGP) since the <b>gnutls_pkcs11_obj_t</b> is format agnostic. Only data are transferred.</p>
<p>If the flag <b>GNUTLS_PKCS11_OBJ_FLAG_OVERWRITE_TRUSTMOD_EXT</b> is specified any certificate read, will have its extensions overwritten by any stapled extensions in the trust module.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>2.12.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
