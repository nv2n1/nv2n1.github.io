---

title: "gnutls_x509_crt_list_import_pkcs11(3)"
name: "gnutls_x509_crt_list_import_pkcs11"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crt_list_import_pkcs11/"
description: "gnutls_x509_crt_list_import_pkcs11 – API function"
---

<p>gnutls_x509_crt_list_import_pkcs11 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/pkcs11.h&gt;
int gnutls_x509_crt_list_import_pkcs11(gnutls_x509_crt_t * certs, unsigned int cert_max, gnutls_pkcs11_obj_t *const objs, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crt_t * certs</dt> 
<dd>A list of certificates of type <b>gnutls_x509_crt_t</b></dd> 
<dt>unsigned int cert_max</dt> 
<dd>The maximum size of the list</dd> 
<dt>gnutls_pkcs11_obj_t *const objs</dt> 
<dd>A list of PKCS 11 objects</dd> 
<dt>unsigned int flags</dt> 
<dd>0 for now</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will import a PKCS 11 certificate list to a list of <b>gnutls_x509_crt_t</b> type. These must not be initialized.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>2.12.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
