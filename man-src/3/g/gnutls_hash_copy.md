---
title: "gnutls_hash_copy(3)"
name: "gnutls_hash_copy"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_hash_copy/"
description: "gnutls_hash_copy – API function"
---

<p>gnutls_hash_copy – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/crypto.h&gt;
gnutls_hash_hd_t gnutls_hash_copy(gnutls_hash_hd_t handle);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_hash_hd_t handle</dt> 
<dd>is a <b>gnutls_hash_hd_t</b> type</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will create a copy of Message Digest context, containing all its current state. Copying contexts for Message Digests registered using <b>gnutls_crypto_register_digest()</b> is not supported and will always result in an error. In addition to that, some of the Message Digest implementations do not support this operation. Applications should check the return value and provide a proper fallback.</p> <h2>RETURNS</h2>
<p>new Message Digest context or NULL in case of an error.</p> <h2>SINCE</h2>
<p>3.6.9</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
