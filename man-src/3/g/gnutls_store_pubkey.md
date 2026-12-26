---

title: "gnutls_store_pubkey(3)"
name: "gnutls_store_pubkey"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_store_pubkey/"
description: "gnutls_store_pubkey – API function"
---

<p>gnutls_store_pubkey – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_store_pubkey(const char * db_name, gnutls_tdb_t tdb, const char * host, const char * service, gnutls_certificate_type_t cert_type, const gnutls_datum_t * cert, time_t expiration, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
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
<dd>The data of the certificate</dd> 
<dt>time_t expiration</dt> 
<dd>The expiration time (use 0 to disable expiration)</dd> 
<dt>unsigned int flags</dt> 
<dd>should be 0.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will store a raw public-key or a public-key provided via a raw (DER-encoded) certificate to the list of stored public keys. The key will be considered valid until the provided expiration time.</p>
<p>The <i>tdb</i> variable if non-null specifies a custom backend for the storage of entries. If it is NULL then the default file backend will be used.</p>
<p>Unless an alternative <i>tdb</i> is provided, the storage format is a textual format consisting of a line for each host with fields separated by '|'. The contents of the fields are a format-identifier which is set to 'g0', the hostname that the rest of the data applies to, the numeric port or host name, the expiration time in seconds since the epoch (0 for no expiration), and a base64 encoding of the raw (DER) public key information (SPKI) of the peer.</p>
<p>As of GnuTLS 3.6.6 this function also accepts raw public keys.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.0.13</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
