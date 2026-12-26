---

title: "gnutls_pubkey_get_openpgp_key_id(3)"
name: "gnutls_pubkey_get_openpgp_key_id"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pubkey_get_openpgp_key_id/"
description: "gnutls_pubkey_get_openpgp_key_id – API function"
---

<p>gnutls_pubkey_get_openpgp_key_id – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/abstract.h&gt;
int gnutls_pubkey_get_openpgp_key_id(gnutls_pubkey_t key, unsigned int flags, unsigned char * output_data, size_t * output_data_size, unsigned int * subkey);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pubkey_t key</dt> 
<dd>Holds the public key</dd> 
<dt>unsigned int flags</dt> 
<dd>should be one of the flags from <b>gnutls_keyid_flags_t</b></dd> 
<dt>unsigned char * output_data</dt> 
<dd>will contain the key ID</dd> 
<dt>size_t * output_data_size</dt> 
<dd>holds the size of output_data (and will be replaced by the actual size of parameters)</dd> 
<dt>unsigned int * subkey</dt> 
<dd>ignored</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function is no-op.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_UNIMPLEMENTED_FEATURE</b>.</p> <h2>SINCE</h2>
<p>2.12.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
