---

title: "gnutls_hmac_fast(3)"
name: "gnutls_hmac_fast"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_hmac_fast/"
description: "gnutls_hmac_fast – API function"
---

<p>gnutls_hmac_fast – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/crypto.h&gt;
int gnutls_hmac_fast(gnutls_mac_algorithm_t algorithm, const void * key, size_t keylen, const void * ptext, size_t ptext_len, void * digest);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_mac_algorithm_t algorithm</dt> 
<dd>the hash algorithm to use</dd> 
<dt>const void * key</dt> 
<dd>the key to use</dd> 
<dt>size_t keylen</dt> 
<dd>the length of the key</dd> 
<dt>const void * ptext</dt> 
<dd>the data to hash</dd> 
<dt>size_t ptext_len</dt> 
<dd>the length of data to hash</dd> 
<dt>void * digest</dt> 
<dd>is the output value of the hash</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This convenience function will hash the given data and return output on a single call. Note, this call will not work for MAC algorithms that require nonce (like UMAC or GMAC).</p> <h2>RETURNS</h2>
<p>Zero or a negative error code on error.</p> <h2>SINCE</h2>
<p>2.10.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
