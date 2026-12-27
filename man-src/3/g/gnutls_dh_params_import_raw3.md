---
title: "gnutls_dh_params_import_raw3(3)"
name: "gnutls_dh_params_import_raw3"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_dh_params_import_raw3/"
description: "gnutls_dh_params_import_raw3 – API function"
---

<p>gnutls_dh_params_import_raw3 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_dh_params_import_raw3(gnutls_dh_params_t dh_params, const gnutls_datum_t * prime, const gnutls_datum_t * q, const gnutls_datum_t * generator);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_dh_params_t dh_params</dt> 
<dd>The parameters</dd> 
<dt>const gnutls_datum_t * prime</dt> 
<dd>holds the new prime</dd> 
<dt>const gnutls_datum_t * q</dt> 
<dd>holds the subgroup if available, otherwise NULL</dd> 
<dt>const gnutls_datum_t * generator</dt> 
<dd>holds the new generator</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will replace the pair of prime and generator for use in the Diffie-Hellman key exchange. The new parameters should be stored in the appropriate gnutls_datum.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error code is returned.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
