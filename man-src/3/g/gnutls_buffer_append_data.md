---
title: "gnutls_buffer_append_data(3)"
name: "gnutls_buffer_append_data"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_buffer_append_data/"
description: "gnutls_buffer_append_data – API function"
---

<p>gnutls_buffer_append_data – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_buffer_append_data(gnutls_buffer_t dest, const void * data, size_t data_size);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_buffer_t dest</dt> 
<dd>the buffer to append to</dd> 
<dt>const void * data</dt> 
<dd>the data</dd> 
<dt>size_t data_size</dt> 
<dd>the size of <i>data</i></dd>
</dl> <h2>DESCRIPTION</h2>
<p>Appends the provided <i>data</i> to the destination buffer.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SUCCESS</b> on success, otherwise a negative error code.</p> <h2>SINCE</h2>
<p>3.4.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
