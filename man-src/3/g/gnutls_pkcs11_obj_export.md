---

title: "gnutls_pkcs11_obj_export(3)"
name: "gnutls_pkcs11_obj_export"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pkcs11_obj_export/"
description: "gnutls_pkcs11_obj_export – API function"
---

<p>gnutls_pkcs11_obj_export – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/pkcs11.h&gt;
int gnutls_pkcs11_obj_export(gnutls_pkcs11_obj_t obj, void * output_data, size_t * output_data_size);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pkcs11_obj_t obj</dt> 
<dd>Holds the object</dd> 
<dt>void * output_data</dt> 
<dd>will contain the object data</dd> 
<dt>size_t * output_data_size</dt> 
<dd>holds the size of output_data (and will be replaced by the actual size of parameters)</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will export the PKCS11 object data. It is normal for data to be inaccessible and in that case <b>GNUTLS_E_INVALID_REQUEST</b> will be returned.</p>
<p>If the buffer provided is not long enough to hold the output, then *output_data_size is updated and GNUTLS_E_SHORT_MEMORY_BUFFER will be returned.</p> <h2>RETURNS</h2>
<p>In case of failure a negative error code will be returned, and <b>GNUTLS_E_SUCCESS</b> (0) on success.</p> <h2>SINCE</h2>
<p>2.12.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
