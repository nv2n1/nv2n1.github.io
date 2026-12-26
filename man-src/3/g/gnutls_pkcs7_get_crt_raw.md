---

title: "gnutls_pkcs7_get_crt_raw(3)"
name: "gnutls_pkcs7_get_crt_raw"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pkcs7_get_crt_raw/"
description: "gnutls_pkcs7_get_crt_raw – API function"
---

<p>gnutls_pkcs7_get_crt_raw – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/pkcs7.h&gt;
int gnutls_pkcs7_get_crt_raw(gnutls_pkcs7_t pkcs7, unsigned indx, void * certificate, size_t * certificate_size);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pkcs7_t pkcs7</dt> 
<dd>should contain a gnutls_pkcs7_t type</dd> 
<dt>unsigned indx</dt> 
<dd>contains the index of the certificate to extract</dd> 
<dt>void * certificate</dt> 
<dd>the contents of the certificate will be copied there (may be null)</dd> 
<dt>size_t * certificate_size</dt> 
<dd>should hold the size of the certificate</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return a certificate of the PKCS7 or RFC2630 certificate set.</p>
<p>After the last certificate has been read <b>GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE</b> will be returned.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value. If the provided buffer is not long enough, then <i>certificate_size</i> is updated and <b>GNUTLS_E_SHORT_MEMORY_BUFFER</b> is returned.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
