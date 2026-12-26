---

title: "gnutls_pkcs11_obj_export3(3)"
name: "gnutls_pkcs11_obj_export3"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pkcs11_obj_export3/"
description: "gnutls_pkcs11_obj_export3 – API function"
---

<p>gnutls_pkcs11_obj_export3 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/pkcs11.h&gt;
int gnutls_pkcs11_obj_export3(gnutls_pkcs11_obj_t obj, gnutls_x509_crt_fmt_t fmt, gnutls_datum_t * out);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pkcs11_obj_t obj</dt> 
<dd>Holds the object</dd> 
<dt>gnutls_x509_crt_fmt_t fmt</dt> 
<dd>The format of the exported data</dd> 
<dt>gnutls_datum_t * out</dt> 
<dd>will contain the object data</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will export the PKCS11 object data. It is normal for data to be inaccessible and in that case <b>GNUTLS_E_INVALID_REQUEST</b> will be returned.</p>
<p>The output buffer is allocated using <b>gnutls_malloc()</b>.</p> <h2>RETURNS</h2>
<p>In case of failure a negative error code will be returned, and <b>GNUTLS_E_SUCCESS</b> (0) on success.</p> <h2>SINCE</h2>
<p>3.2.7</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
