---
title: "gnutls_pkcs8_info(3)"
name: "gnutls_pkcs8_info"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pkcs8_info/"
description: "gnutls_pkcs8_info – API function"
---

<p>gnutls_pkcs8_info – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_pkcs8_info(const gnutls_datum_t * data, gnutls_x509_crt_fmt_t format, unsigned int * schema, unsigned int * cipher, void * salt, unsigned int * salt_size, unsigned int * iter_count, char ** oid);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const gnutls_datum_t * data</dt> 
<dd>Holds the PKCS <b>8</b> data</dd> 
<dt>gnutls_x509_crt_fmt_t format</dt> 
<dd>the format of the PKCS <b>8</b> data</dd> 
<dt>unsigned int * schema</dt> 
<dd>indicate the schema as one of <b>gnutls_pkcs_encrypt_flags_t</b></dd> 
<dt>unsigned int * cipher</dt> 
<dd>the cipher used as <b>gnutls_cipher_algorithm_t</b></dd> 
<dt>void * salt</dt> 
<dd>PBKDF2 salt (if non-NULL then <i>salt_size</i> initially holds its size)</dd> 
<dt>unsigned int * salt_size</dt> 
<dd>PBKDF2 salt size</dd> 
<dt>unsigned int * iter_count</dt> 
<dd>PBKDF2 iteration count</dd> 
<dt>char ** oid</dt> 
<dd>if non-NULL it will contain an allocated null-terminated variable with the OID</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will provide information on the algorithms used in a particular PKCS <b>8</b> structure. If the structure algorithms are unknown the code <b>GNUTLS_E_UNKNOWN_CIPHER_TYPE</b> will be returned, and only <i>oid</i> , will be set. That is, <i>oid</i> will be set on encrypted PKCS <b>8</b> structures whether supported or not. It must be deinitialized using <b>gnutls_free()</b>. The other variables are only set on supported structures.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_INVALID_REQUEST</b> if the provided structure isn't an encrypted key, <b>GNUTLS_E_UNKNOWN_CIPHER_TYPE</b> if the structure's encryption isn't supported, or another negative error code in case of a failure. Zero on success.</p> <h2>SINCE</h2>
<p>3.4.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
