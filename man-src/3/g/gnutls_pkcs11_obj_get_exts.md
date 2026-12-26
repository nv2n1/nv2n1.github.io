---

title: "gnutls_pkcs11_obj_get_exts(3)"
name: "gnutls_pkcs11_obj_get_exts"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pkcs11_obj_get_exts/"
description: "gnutls_pkcs11_obj_get_exts – API function"
---

<p>gnutls_pkcs11_obj_get_exts – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/pkcs11.h&gt;
int gnutls_pkcs11_obj_get_exts(gnutls_pkcs11_obj_t obj, gnutls_x509_ext_st ** exts, unsigned int * exts_size, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pkcs11_obj_t obj</dt> 
<dd>should contain a <b>gnutls_pkcs11_obj_t</b> type</dd> 
<dt>gnutls_x509_ext_st ** exts</dt> 
<dd>a pointer to a <b>gnutls_x509_ext_st</b> pointer</dd> 
<dt>unsigned int * exts_size</dt> 
<dd>will be updated with the number of <i>exts</i></dd> 
<dt>unsigned int flags</dt> 
<dd>Or sequence of <b>GNUTLS_PKCS11_OBJ_</b>* flags</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return information about attached extensions that associate to the provided object (which should be a certificate). The extensions are the attached p11-kit trust module extensions.</p>
<p>Each element of <i>exts</i> must be deinitialized using <b>gnutls_x509_ext_deinit()</b> while <i>exts</i> should be deallocated using <b>gnutls_free()</b>.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SUCCESS</b> (0) on success or a negative error code on error.</p> <h2>SINCE</h2>
<p>3.3.8</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
