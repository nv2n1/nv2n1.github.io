---

title: "gnutls_check_version(3)"
name: "gnutls_check_version"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_check_version/"
description: "gnutls_check_version – API function"
---

<p>gnutls_check_version – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
const char * gnutls_check_version(const char * req_version);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * req_version</dt> 
<dd>version string to compare with, or <b>NULL</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Check the GnuTLS Library version against the provided string. See <b>GNUTLS_VERSION</b> for a suitable <i>req_version</i> string.</p>
<p>See also <b>gnutls_check_version_numeric()</b>, which provides this functionality as a macro.</p> <h2>RETURNS</h2>
<p>Check that the version of the library is at minimum the one given as a string in <i>req_version</i> and return the actual version string of the library; return <b>NULL</b> if the condition is not met. If <b>NULL</b> is passed to this function no check is done and only the version string is returned.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
