---
title: "gnutls_hash_squeeze(3)"
name: "gnutls_hash_squeeze"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_hash_squeeze/"
description: "gnutls_hash_squeeze – API function"
---

<p>gnutls_hash_squeeze – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/crypto.h&gt;
int gnutls_hash_squeeze(gnutls_hash_hd_t handle, void * output, size_t length);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_hash_hd_t handle</dt> 
<dd>a <b>gnutls_hash_hd_t</b></dd> 
<dt>void * output</dt> 
<dd>destination to store the output; must be equal to or larger than <i>length</i></dd> 
<dt>size_t length</dt> 
<dd>length of <i>output</i></dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will extract digest output of <i>length</i> bytes. The <i>handle</i> must be initialized with <b>gnutls_hash_init()</b> as an extended output function (XOF), such as <b>GNUTLS_DIG_SHAKE_128</b> or <b>GNUTLS_DIG_SHAKE_256</b>.</p>
<p>This function can be called multiple times. To reset the state of <i>handle</i> , call <b>gnutls_hash_deinit()</b> with <b>NULL</b> as the digest argument.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SUCCESS</b> (0) on success; negative error code otherwise.</p> <h2>SINCE</h2>
<p>3.8.6</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
