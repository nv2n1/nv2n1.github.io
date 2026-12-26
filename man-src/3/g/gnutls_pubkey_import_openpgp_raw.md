---

title: "gnutls_pubkey_import_openpgp_raw(3)"
name: "gnutls_pubkey_import_openpgp_raw"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pubkey_import_openpgp_raw/"
description: "gnutls_pubkey_import_openpgp_raw – API function"
---

<p>gnutls_pubkey_import_openpgp_raw – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/abstract.h&gt;
int gnutls_pubkey_import_openpgp_raw(gnutls_pubkey_t pkey, const gnutls_datum_t * data, gnutls_openpgp_crt_fmt_t format, const gnutls_openpgp_keyid_t keyid, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pubkey_t pkey</dt> 
<dd>The public key</dd> 
<dt>const gnutls_datum_t * data</dt> 
<dd>The public key data to be imported</dd> 
<dt>gnutls_openpgp_crt_fmt_t format</dt> 
<dd>The format of the public key</dd> 
<dt>const gnutls_openpgp_keyid_t keyid</dt> 
<dd>The key id to use (optional)</dd> 
<dt>unsigned int flags</dt> 
<dd>Should be zero</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function is no-op.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_UNIMPLEMENTED_FEATURE</b>.</p> <h2>SINCE</h2>
<p>3.1.3</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
