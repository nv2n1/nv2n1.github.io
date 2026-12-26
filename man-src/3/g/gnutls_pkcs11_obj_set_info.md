---

title: "gnutls_pkcs11_obj_set_info(3)"
name: "gnutls_pkcs11_obj_set_info"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pkcs11_obj_set_info/"
description: "gnutls_pkcs11_obj_set_info – API function"
---

<p>gnutls_pkcs11_obj_set_info – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/pkcs11.h&gt;
int gnutls_pkcs11_obj_set_info(gnutls_pkcs11_obj_t obj, gnutls_pkcs11_obj_info_t itype, const void * data, size_t data_size, unsigned flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pkcs11_obj_t obj</dt> 
<dd>should contain a <b>gnutls_pkcs11_obj_t</b> type</dd> 
<dt>gnutls_pkcs11_obj_info_t itype</dt> 
<dd>Denotes the type of information to be set</dd> 
<dt>const void * data</dt> 
<dd>the data to set</dd> 
<dt>size_t data_size</dt> 
<dd>the size of data</dd> 
<dt>unsigned flags</dt> 
<dd>Or sequence of GNUTLS_PKCS11_OBJ_* flags</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will set attributes on the provided object. Available options for <i>itype</i> are <b>GNUTLS_PKCS11_OBJ_LABEL</b>, <b>GNUTLS_PKCS11_OBJ_ID_HEX</b>, and <b>GNUTLS_PKCS11_OBJ_ID</b>.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SUCCESS</b> (0) on success or a negative error code on error.</p> <h2>SINCE</h2>
<p>3.4.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
