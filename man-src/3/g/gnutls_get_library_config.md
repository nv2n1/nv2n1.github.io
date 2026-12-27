---
title: "gnutls_get_library_config(3)"
name: "gnutls_get_library_config"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_get_library_config/"
description: "gnutls_get_library_config – API function"
---

<p>gnutls_get_library_config – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
const gnutls_library_config_st * gnutls_get_library_config( void);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt> void</dt> 

</dl> <h2>DESCRIPTION</h2>
<p>Returns the library configuration as key value pairs. Currently defined keys are:</p>
<p>- fips-module-name: the name of the FIPS140 module</p>
<p>- fips-module-version: the version of the FIPS140 module</p>
<p>- libgnutls-soname: the SONAME of the library itself</p>
<p>- libnettle-soname: the library SONAME of linked libnettle</p>
<p>- libhogweed-soname: the library SONAME of linked libhogweed</p>
<p>- libgmp-soname: the library SONAME of linked libgmp</p>
<p>- hardware-features: enabled hardware support features</p>
<p>- tls-features: enabled TLS protocol features</p> <h2>RETURNS</h2>
<p>a NUL-terminated <b>gnutls_library_config_st</b> array</p> <h2>SINCE</h2>
<p>3.7.3</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
