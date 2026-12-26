---

title: "gnutls_x509_crt_get_issuer_unique_id(3)"
name: "gnutls_x509_crt_get_issuer_unique_id"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crt_get_issuer_unique_id/"
description: "gnutls_x509_crt_get_issuer_unique_id – API function"
---

<p>gnutls_x509_crt_get_issuer_unique_id – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crt_get_issuer_unique_id(gnutls_x509_crt_t crt, char * buf, size_t * buf_size);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crt_t crt</dt> 
<dd>Holds the certificate</dd> 
<dt>char * buf</dt> 
<dd>user allocated memory buffer, will hold the unique id</dd> 
<dt>size_t * buf_size</dt> 
<dd>size of user allocated memory buffer (on input), will hold actual size of the unique ID on return.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will extract the issuerUniqueID value (if present) for the given certificate.</p>
<p>If the user allocated memory buffer is not large enough to hold the full subjectUniqueID, then a GNUTLS_E_SHORT_MEMORY_BUFFER error will be returned, and buf_size will be set to the actual length.</p>
<p>This function had a bug prior to 3.4.8 that prevented the setting of <b>NULL</b> <i>buf</i> to discover the <i>buf_size</i> . To use this function safely with the older versions the <i>buf</i> must be a valid buffer that can hold at least a single byte if <i>buf_size</i> is zero.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SUCCESS</b> on success, otherwise a negative error code.</p> <h2>SINCE</h2>
<p>2.12.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
