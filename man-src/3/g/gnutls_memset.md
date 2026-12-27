---
title: "gnutls_memset(3)"
name: "gnutls_memset"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_memset/"
description: "gnutls_memset – API function"
---

<p>gnutls_memset – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
void gnutls_memset(void * data, int c, size_t size);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>void * data</dt> 
<dd>the memory to set</dd> 
<dt>int c</dt> 
<dd>the constant byte to fill the memory with</dd> 
<dt>size_t size</dt> 
<dd>the size of memory</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will operate similarly to <b>memset()</b>, but will not be optimized out by the compiler.</p> <h2>SINCE</h2>
<p>3.4.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
