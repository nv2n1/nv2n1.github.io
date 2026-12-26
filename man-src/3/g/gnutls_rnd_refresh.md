---

title: "gnutls_rnd_refresh(3)"
name: "gnutls_rnd_refresh"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_rnd_refresh/"
description: "gnutls_rnd_refresh – API function"
---

<p>gnutls_rnd_refresh – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/crypto.h&gt;
void gnutls_rnd_refresh( void);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt> void</dt> 

</dl> <h2>DESCRIPTION</h2>
<p>This function refreshes the random generator state. That is the current precise time, CPU usage, and other values are input into its state.</p>
<p>On a slower rate input from /dev/urandom is mixed too.</p> <h2>SINCE</h2>
<p>3.1.7</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
