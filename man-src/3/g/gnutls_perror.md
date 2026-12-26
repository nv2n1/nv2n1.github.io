---

title: "gnutls_perror(3)"
name: "gnutls_perror"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_perror/"
description: "gnutls_perror – API function"
---

<p>gnutls_perror – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
void gnutls_perror(int error);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>int error</dt> 
<dd>is a GnuTLS error code, a negative error code</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function is like <b>perror()</b>. The only difference is that it accepts an error number returned by a gnutls function.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
