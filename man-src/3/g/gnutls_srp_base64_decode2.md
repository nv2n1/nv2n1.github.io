---
title: "gnutls_srp_base64_decode2(3)"
name: "gnutls_srp_base64_decode2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_srp_base64_decode2/"
description: "gnutls_srp_base64_decode2 – API function"
---

<p>gnutls_srp_base64_decode2 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_srp_base64_decode2(const gnutls_datum_t * b64_data, gnutls_datum_t * result);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const gnutls_datum_t * b64_data</dt> 
<dd>contains the encoded data</dd> 
<dt>gnutls_datum_t * result</dt> 
<dd>the place where decoded data lie</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will decode the given encoded data. The decoded data will be allocated, and stored into result. It will decode using the base64 algorithm as used in libsrp.</p>
<p>You should use <b>gnutls_free()</b> to free the returned data.</p>
<p>Warning! This base64 encoding is not the &quot;standard&quot; encoding, so do not use it for non-SRP purposes.</p> <h2>RETURNS</h2>
<p>0 on success, or an error code.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
