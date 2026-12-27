---
title: "gnutls_privkey_import_ext4(3)"
name: "gnutls_privkey_import_ext4"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_privkey_import_ext4/"
description: "gnutls_privkey_import_ext4 – API function"
---

<p>gnutls_privkey_import_ext4 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/abstract.h&gt;
int gnutls_privkey_import_ext4(gnutls_privkey_t pkey, void * userdata, gnutls_privkey_sign_data_func sign_data_fn, gnutls_privkey_sign_hash_func sign_hash_fn, gnutls_privkey_decrypt_func decrypt_fn, gnutls_privkey_deinit_func deinit_fn, gnutls_privkey_info_func info_fn, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_privkey_t pkey</dt> 
<dd>The private key</dd> 
<dt>void * userdata</dt> 
<dd>private data to be provided to the callbacks</dd> 
<dt>gnutls_privkey_sign_data_func sign_data_fn</dt> 
<dd>callback for signature operations (may be <b>NULL</b>)</dd> 
<dt>gnutls_privkey_sign_hash_func sign_hash_fn</dt> 
<dd>callback for signature operations (may be <b>NULL</b>)</dd> 
<dt>gnutls_privkey_decrypt_func decrypt_fn</dt> 
<dd>callback for decryption operations (may be <b>NULL</b>)</dd> 
<dt>gnutls_privkey_deinit_func deinit_fn</dt> 
<dd>a deinitialization function</dd> 
<dt>gnutls_privkey_info_func info_fn</dt> 
<dd>returns info about the public key algorithm (should not be <b>NULL</b>)</dd> 
<dt>unsigned int flags</dt> 
<dd>Flags for the import</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will associate the given callbacks with the <b>gnutls_privkey_t</b> type. At least one of the callbacks must be non-null. If a deinitialization function is provided then flags is assumed to contain <b>GNUTLS_PRIVKEY_IMPORT_AUTO_RELEASE</b>.</p>
<p>Note that in contrast with the signing function of <b>gnutls_privkey_import_ext3()</b>, the signing functions provided to this function take explicitly the signature algorithm as parameter and different functions are provided to sign the data and hashes.</p>
<p>The <i>sign_hash_fn</i> is to be called to sign pre-hashed data. The input to the callback is the output of the hash (such as SHA256) corresponding to the signature algorithm. For RSA PKCS<b>1</b> signatures, the signature algorithm can be set to <b>GNUTLS_SIGN_RSA_RAW</b>, and in that case the data should be handled as if they were an RSA PKCS<b>1</b> DigestInfo structure.</p>
<p>The <i>sign_data_fn</i> is to be called to sign data. The input data will be he data to be signed (and hashed), with the provided signature algorithm. This function is to be used for signature algorithms like Ed25519 which cannot take pre-hashed data as input.</p>
<p>When both <i>sign_data_fn</i> and <i>sign_hash_fn</i> functions are provided they must be able to operate on all the supported signature algorithms, unless prohibited by the type of the algorithm (e.g., as with Ed25519).</p>
<p>The <i>info_fn</i> must provide information on the signature algorithms supported by this private key, and should support the flags <b>GNUTLS_PRIVKEY_INFO_PK_ALGO</b>, <b>GNUTLS_PRIVKEY_INFO_HAVE_SIGN_ALGO</b> and <b>GNUTLS_PRIVKEY_INFO_PK_ALGO_BITS</b>. It must return -1 on unknown flags.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.6.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
