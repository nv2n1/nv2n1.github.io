---

title: "gnutls_fips140_mode_enabled(3)"
name: "gnutls_fips140_mode_enabled"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_fips140_mode_enabled/"
description: "gnutls_fips140_mode_enabled – API function"
---

<p>gnutls_fips140_mode_enabled – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
unsigned gnutls_fips140_mode_enabled( void);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt> void</dt> 

</dl> <h2>DESCRIPTION</h2>
<p>Checks whether this library is in FIPS140 mode. The returned value corresponds to the library mode as set with <b>gnutls_fips140_set_mode()</b>.</p>
<p>If <b>gnutls_fips140_set_mode()</b> was called with <b>GNUTLS_FIPS140_SET_MODE_THREAD</b> then this function will return the current thread's FIPS140 mode, otherwise the global value is returned.</p> <h2>RETURNS</h2>
<p>return non-zero if true or zero if false.</p> <h2>SINCE</h2>
<p>3.3.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
