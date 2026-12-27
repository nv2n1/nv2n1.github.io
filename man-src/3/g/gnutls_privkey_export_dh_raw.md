---
title: "gnutls_privkey_export_dh_raw(3)"
name: "gnutls_privkey_export_dh_raw"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_privkey_export_dh_raw/"
description: "gnutls_privkey_export_dh_raw – API function"
---

<p>gnutls_privkey_export_dh_raw – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/abstract.h&gt;
int gnutls_privkey_export_dh_raw(gnutls_privkey_t key, gnutls_dh_params_t params, gnutls_datum_t * y, gnutls_datum_t * x, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_privkey_t key</dt> 
<dd>Holds the private key</dd> 
<dt>gnutls_dh_params_t params</dt> 
<dd>will hold the Diffie-Hellman parameters (optional), must be initialized</dd> 
<dt>gnutls_datum_t * y</dt> 
<dd>will hold the y (optional)</dd> 
<dt>gnutls_datum_t * x</dt> 
<dd>will hold the x</dd> 
<dt>unsigned int flags</dt> 
<dd>flags from <b>gnutls_abstract_export_flags_t</b></dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will export the Diffie-Hellman private key parameter found in the given <b>gnutls_privkey_t</b> structure. The new parameter will be allocated using <b>gnutls_malloc()</b> and will be stored in the appropriate datum.</p>
<p>To retrieve other parameters common in both public key and private key, use <b>gnutls_dh_params_export_raw()</b>.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SUCCESS</b> on success, otherwise a negative error code.</p> <h2>SINCE</h2>
<p>3.8.2</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
