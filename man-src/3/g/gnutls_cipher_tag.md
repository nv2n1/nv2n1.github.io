---

title: "gnutls_cipher_tag(3)"
name: "gnutls_cipher_tag"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_cipher_tag/"
description: "gnutls_cipher_tag – API function"
---

<p>gnutls_cipher_tag – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/crypto.h&gt;
int gnutls_cipher_tag(gnutls_cipher_hd_t handle, void * tag, size_t tag_size);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_cipher_hd_t handle</dt> 
<dd>is a <b>gnutls_cipher_hd_t</b> type</dd> 
<dt>void * tag</dt> 
<dd>will hold the tag</dd> 
<dt>size_t tag_size</dt> 
<dd>the length of the tag to return</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function operates on authenticated encryption with associated data (AEAD) ciphers and will return the output tag.</p> <h2>RETURNS</h2>
<p>Zero or a negative error code on error.</p> <h2>SINCE</h2>
<p>3.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
