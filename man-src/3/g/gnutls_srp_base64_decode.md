---
title: "gnutls_srp_base64_decode(3)"
name: "gnutls_srp_base64_decode"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_srp_base64_decode/"
description: "gnutls_srp_base64_decode – API function"
---

<p>gnutls_srp_base64_decode – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_srp_base64_decode(const gnutls_datum_t * b64_data, char * result, size_t * result_size);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const gnutls_datum_t * b64_data</dt> 
<dd>contain the encoded data</dd> 
<dt>char * result</dt> 
<dd>the place where decoded data will be copied</dd> 
<dt>size_t * result_size</dt> 
<dd>holds the size of the result</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will decode the given encoded data, using the base64 encoding found in libsrp.</p>
<p>Note that <i>b64_data</i> should be null terminated.</p>
<p>Warning! This base64 encoding is not the &quot;standard&quot; encoding, so do not use it for non-SRP purposes.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SHORT_MEMORY_BUFFER</b> if the buffer given is not long enough, or 0 on success.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
