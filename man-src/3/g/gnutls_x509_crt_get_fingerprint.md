---

title: "gnutls_x509_crt_get_fingerprint(3)"
name: "gnutls_x509_crt_get_fingerprint"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crt_get_fingerprint/"
description: "gnutls_x509_crt_get_fingerprint – API function"
---

<p>gnutls_x509_crt_get_fingerprint – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crt_get_fingerprint(gnutls_x509_crt_t cert, gnutls_digest_algorithm_t algo, void * buf, size_t * buf_size);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crt_t cert</dt> 
<dd>should contain a <b>gnutls_x509_crt_t</b> type</dd> 
<dt>gnutls_digest_algorithm_t algo</dt> 
<dd>is a digest algorithm</dd> 
<dt>void * buf</dt> 
<dd>a pointer to a structure to hold the fingerprint (may be null)</dd> 
<dt>size_t * buf_size</dt> 
<dd>initially holds the size of <i>buf</i></dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will calculate and copy the certificate's fingerprint in the provided buffer. The fingerprint is a hash of the DER-encoded data of the certificate.</p>
<p>If the buffer is null then only the size will be filled.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SHORT_MEMORY_BUFFER</b> if the provided buffer is not long enough, and in that case the *buf_size will be updated with the required size. On success 0 is returned.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
