---
title: "gnutls_pkcs11_obj_list_import_url3(3)"
name: "gnutls_pkcs11_obj_list_import_url3"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pkcs11_obj_list_import_url3/"
description: "gnutls_pkcs11_obj_list_import_url3 – API function"
---

<p>gnutls_pkcs11_obj_list_import_url3 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/pkcs11.h&gt;
int gnutls_pkcs11_obj_list_import_url3(gnutls_pkcs11_obj_t * p_list, unsigned int * n_list, const char * url, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pkcs11_obj_t * p_list</dt> 
<dd>An uninitialized object list (may be <b>NULL</b>)</dd> 
<dt>unsigned int * n_list</dt> 
<dd>Initially should hold the maximum size of the list. Will contain the actual size.</dd> 
<dt>const char * url</dt> 
<dd>A PKCS 11 url identifying a set of objects</dd> 
<dt>unsigned int flags</dt> 
<dd>Or sequence of GNUTLS_PKCS11_OBJ_* flags</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will initialize and set values to an object list by using all objects identified by a PKCS 11 URL.</p>
<p>This function will enumerate all the objects specified by the PKCS<b>11</b> URL provided. It expects an already allocated <i>p_list</i> which has * <i>n_list</i> elements, and that value will be updated to the actual number of present objects. The <br/> <i>p_list</i> objects will be initialized and set by this function. To obtain a list of all available objects use a <i>url</i> of 'pkcs11:'.</p>
<p>All returned objects must be deinitialized using <b>gnutls_pkcs11_obj_deinit()</b>.</p>
<p>The supported in this function <i>flags</i> are <b>GNUTLS_PKCS11_OBJ_FLAG_LOGIN</b>, <b>GNUTLS_PKCS11_OBJ_FLAG_LOGIN_SO</b>, <b>GNUTLS_PKCS11_OBJ_FLAG_PRESENT_IN_TRUSTED_MODULE</b>, <b>GNUTLS_PKCS11_OBJ_FLAG_CRT</b>, <b>GNUTLS_PKCS11_OBJ_FLAG_PUBKEY</b>, <b>GNUTLS_PKCS11_OBJ_FLAG_PRIVKEY</b>, <b>GNUTLS_PKCS11_OBJ_FLAG_WITH_PRIVKEY</b>, <b>GNUTLS_PKCS11_OBJ_FLAG_MARK_CA</b>, <b>GNUTLS_PKCS11_OBJ_FLAG_MARK_TRUSTED</b>, and since 3.5.1 the <b>GNUTLS_PKCS11_OBJ_FLAG_OVERWRITE_TRUSTMOD_EXT</b>.</p>
<p>On versions of GnuTLS prior to 3.4.0 the equivalent function was <b>gnutls_pkcs11_obj_list_import_url()</b>. That is also available on this version as a macro which maps to this function.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.4.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
