---

title: "gnutls_fingerprint(3)"
name: "gnutls_fingerprint"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_fingerprint/"
description: "gnutls_fingerprint – API function"
---

<p>gnutls_fingerprint – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_fingerprint(gnutls_digest_algorithm_t algo, const gnutls_datum_t * data, void * result, size_t * result_size);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_digest_algorithm_t algo</dt> 
<dd>is a digest algorithm</dd> 
<dt>const gnutls_datum_t * data</dt> 
<dd>is the data</dd> 
<dt>void * result</dt> 
<dd>is the place where the result will be copied (may be null).</dd> 
<dt>size_t * result_size</dt> 
<dd>should hold the size of the result. The actual size of the returned result will also be copied there.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will calculate a fingerprint (actually a hash), of the given data. The result is not printable data. You should convert it to hex, or to something else printable.</p>
<p>This is the usual way to calculate a fingerprint of an X.509 DER encoded certificate. Note however that the fingerprint of an OpenPGP certificate is not just a hash and cannot be calculated with this function.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise an error code is returned.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
