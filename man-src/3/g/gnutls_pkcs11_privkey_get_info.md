---

title: "gnutls_pkcs11_privkey_get_info(3)"
name: "gnutls_pkcs11_privkey_get_info"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pkcs11_privkey_get_info/"
description: "gnutls_pkcs11_privkey_get_info – API function"
---

<p>gnutls_pkcs11_privkey_get_info – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/pkcs11.h&gt;
int gnutls_pkcs11_privkey_get_info(gnutls_pkcs11_privkey_t pkey, gnutls_pkcs11_obj_info_t itype, void * output, size_t * output_size);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pkcs11_privkey_t pkey</dt> 
<dd>should contain a <b>gnutls_pkcs11_privkey_t</b> type</dd> 
<dt>gnutls_pkcs11_obj_info_t itype</dt> 
<dd>Denotes the type of information requested</dd> 
<dt>void * output</dt> 
<dd>where output will be stored</dd> 
<dt>size_t * output_size</dt> 
<dd>contains the maximum size of the output and will be overwritten with actual</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return information about the PKCS 11 private key such as the label, id as well as token information where the key is stored. When output is text it returns null terminated string although <b>output_size</b> contains the size of the actual data only.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SUCCESS</b> (0) on success or a negative error code on error.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
