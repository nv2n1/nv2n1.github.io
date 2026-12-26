---

title: "gnutls_rnd(3)"
name: "gnutls_rnd"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_rnd/"
description: "gnutls_rnd – API function"
---

<p>gnutls_rnd – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/crypto.h&gt;
int gnutls_rnd(gnutls_rnd_level_t level, void * data, size_t len);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_rnd_level_t level</dt> 
<dd>a security level</dd> 
<dt>void * data</dt> 
<dd>place to store random bytes</dd> 
<dt>size_t len</dt> 
<dd>The requested size</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will generate random data and store it to output buffer. The value of <i>level</i> should be one of <b>GNUTLS_RND_NONCE</b>, <b>GNUTLS_RND_RANDOM</b> and <b>GNUTLS_RND_KEY</b>. See the manual and <b>gnutls_rnd_level_t</b> for detailed information.</p>
<p>This function is thread-safe and also fork-safe.</p> <h2>RETURNS</h2>
<p>Zero on success, or a negative error code on error.</p> <h2>SINCE</h2>
<p>2.12.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
