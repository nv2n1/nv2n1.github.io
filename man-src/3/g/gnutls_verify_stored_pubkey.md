---

title: "gnutls_verify_stored_pubkey(3)"
name: "gnutls_verify_stored_pubkey"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_verify_stored_pubkey/"
description: "gnutls_verify_stored_pubkey – API function"
---

<p>gnutls_verify_stored_pubkey – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_verify_stored_pubkey(const char * db_name, gnutls_tdb_t tdb, const char * host, const char * service, gnutls_certificate_type_t cert_type, const gnutls_datum_t * cert, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * db_name</dt> 
<dd>A file specifying the stored keys (use NULL for the default)</dd> 
<dt>gnutls_tdb_t tdb</dt> 
<dd>A storage structure or NULL to use the default</dd> 
<dt>const char * host</dt> 
<dd>The peer's name</dd> 
<dt>const char * service</dt> 
<dd>non-NULL if this key is specific to a service (e.g. http)</dd> 
<dt>gnutls_certificate_type_t cert_type</dt> 
<dd>The type of the certificate</dd> 
<dt>const gnutls_datum_t * cert</dt> 
<dd>The raw (der) data of the certificate</dd> 
<dt>unsigned int flags</dt> 
<dd>should be 0.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will try to verify a raw public-key or a public-key provided via a raw (DER-encoded) certificate using a list of stored public keys. The <i>service</i> field if non-NULL should be a port number.</p>
<p>The <i>db_name</i> variable if non-null specifies a custom backend for the retrieval of entries. If it is NULL then the default file backend will be used. In POSIX-like systems the file backend uses the $HOME/.gnutls/known_hosts file.</p>
<p>Note that if the custom storage backend is provided the retrieval function should return <b>GNUTLS_E_CERTIFICATE_KEY_MISMATCH</b> if the host/service pair is found but key doesn't match, <b>GNUTLS_E_NO_CERTIFICATE_FOUND</b> if no such host/service with the given key is found, and 0 if it was found. The storage function should return 0 on success.</p>
<p>As of GnuTLS 3.6.6 this function also verifies raw public keys.</p> <h2>RETURNS</h2>
<p>If no associated public key is found then <b>GNUTLS_E_NO_CERTIFICATE_FOUND</b> will be returned. If a key is found but does not match <b>GNUTLS_E_CERTIFICATE_KEY_MISMATCH</b> is returned. On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, or a negative error value on other errors.</p> <h2>SINCE</h2>
<p>3.0.13</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
