---

title: "gnutls_est_record_overhead_size(3)"
name: "gnutls_est_record_overhead_size"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_est_record_overhead_size/"
description: "gnutls_est_record_overhead_size – API function"
---

<p>gnutls_est_record_overhead_size – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
size_t gnutls_est_record_overhead_size(gnutls_protocol_t version, gnutls_cipher_algorithm_t cipher, gnutls_mac_algorithm_t mac, gnutls_compression_method_t comp, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_protocol_t version</dt> 
<dd>is a <b>gnutls_protocol_t</b> value</dd> 
<dt>gnutls_cipher_algorithm_t cipher</dt> 
<dd>is a <b>gnutls_cipher_algorithm_t</b> value</dd> 
<dt>gnutls_mac_algorithm_t mac</dt> 
<dd>is a <b>gnutls_mac_algorithm_t</b> value</dd> 
<dt>gnutls_compression_method_t comp</dt> 
<dd>is a <b>gnutls_compression_method_t</b> value (ignored)</dd> 
<dt>unsigned int flags</dt> 
<dd>must be zero</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return the set size in bytes of the overhead due to TLS (or DTLS) per record.</p>
<p>Note that this function may provide inaccurate values when TLS extensions that modify the record format are negotiated. In these cases a more accurate value can be obtained using <b>gnutls_record_overhead_size()</b> after a completed handshake.</p> <h2>SINCE</h2>
<p>3.2.2</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
