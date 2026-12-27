---
title: "gnutls_crypto_register_mac(3)"
name: "gnutls_crypto_register_mac"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_crypto_register_mac/"
description: "gnutls_crypto_register_mac – API function"
---

<p>gnutls_crypto_register_mac – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/crypto.h&gt;
int gnutls_crypto_register_mac(gnutls_mac_algorithm_t algorithm, int priority, gnutls_mac_init_func init, gnutls_mac_setkey_func setkey, gnutls_mac_setnonce_func setnonce, gnutls_mac_hash_func hash, gnutls_mac_output_func output, gnutls_mac_deinit_func deinit, gnutls_mac_fast_func hash_fast);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_mac_algorithm_t algorithm</dt> 
<dd>is the gnutls MAC identifier</dd> 
<dt>int priority</dt> 
<dd>is the priority of the algorithm</dd> 
<dt>gnutls_mac_init_func init</dt> 
<dd>A function which initializes the MAC</dd> 
<dt>gnutls_mac_setkey_func setkey</dt> 
<dd>A function which sets the key of the MAC</dd> 
<dt>gnutls_mac_setnonce_func setnonce</dt> 
<dd>A function which sets the nonce for the mac (may be <b>NULL</b> for common MAC algorithms)</dd> 
<dt>gnutls_mac_hash_func hash</dt> 
<dd>Perform the hash operation</dd> 
<dt>gnutls_mac_output_func output</dt> 
<dd>Provide the output of the MAC</dd> 
<dt>gnutls_mac_deinit_func deinit</dt> 
<dd>A function which deinitializes the MAC</dd> 
<dt>gnutls_mac_fast_func hash_fast</dt> 
<dd>Perform the MAC operation in one go</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will register a MAC algorithm to be used by gnutls. Any algorithm registered will override the included algorithms and by convention kernel implemented algorithms have priority of 90 and CPU-assisted of 80. The algorithm with the lowest priority will be used by gnutls.</p> <h2>DEPRECATED</h2>
<p>since 3.7.0 it is no longer possible to override cipher implementation</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SUCCESS</b> on success, otherwise a negative error code.</p> <h2>SINCE</h2>
<p>3.4.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
