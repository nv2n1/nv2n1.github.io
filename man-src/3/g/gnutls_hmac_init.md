---

title: "gnutls_hmac_init(3)"
name: "gnutls_hmac_init"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_hmac_init/"
description: "gnutls_hmac_init – API function"
---

<p>gnutls_hmac_init – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/crypto.h&gt;
int gnutls_hmac_init(gnutls_hmac_hd_t * dig, gnutls_mac_algorithm_t algorithm, const void * key, size_t keylen);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_hmac_hd_t * dig</dt> 
<dd>is a <b>gnutls_hmac_hd_t</b> type</dd> 
<dt>gnutls_mac_algorithm_t algorithm</dt> 
<dd>the HMAC algorithm to use</dd> 
<dt>const void * key</dt> 
<dd>the key to be used for encryption</dd> 
<dt>size_t keylen</dt> 
<dd>the length of the key</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will initialize an context that can be used to produce a Message Authentication Code (MAC) of data. This will effectively use the current crypto backend in use by gnutls or the cryptographic accelerator in use.</p>
<p>Note that despite the name of this function, it can be used for other MAC algorithms than HMAC.</p> <h2>RETURNS</h2>
<p>Zero or a negative error code on error.</p> <h2>SINCE</h2>
<p>2.10.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
