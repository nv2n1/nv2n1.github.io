---

title: "gnutls_error_is_fatal(3)"
name: "gnutls_error_is_fatal"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_error_is_fatal/"
description: "gnutls_error_is_fatal – API function"
---

<p>gnutls_error_is_fatal – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_error_is_fatal(int error);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>int error</dt> 
<dd>is a GnuTLS error code, a negative error code</dd>
</dl> <h2>DESCRIPTION</h2>
<p>If a GnuTLS function returns a negative error code you may feed that value to this function to see if the error condition is fatal to a TLS session (i.e., must be terminated).</p>
<p>Note that you may also want to check the error code manually, since some non-fatal errors to the protocol (such as a warning alert or a rehandshake request) may be fatal for your program.</p>
<p>This function is only useful if you are dealing with errors from functions that relate to a TLS session (e.g., record layer or handshake layer handling functions).</p> <h2>RETURNS</h2>
<p>Non-zero value on fatal errors or zero on non-fatal.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
