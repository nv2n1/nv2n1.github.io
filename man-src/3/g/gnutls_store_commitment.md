---

title: "gnutls_store_commitment(3)"
name: "gnutls_store_commitment"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_store_commitment/"
description: "gnutls_store_commitment – API function"
---

<p>gnutls_store_commitment – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_store_commitment(const char * db_name, gnutls_tdb_t tdb, const char * host, const char * service, gnutls_digest_algorithm_t hash_algo, const gnutls_datum_t * hash, time_t expiration, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * db_name</dt> 
<dd>A file specifying the stored keys (use NULL for the default)</dd> 
<dt>gnutls_tdb_t tdb</dt> 
<dd>A storage structure or NULL to use the default</dd> 
<dt>const char * host</dt> 
<dd>The peer's name</dd> 
<dt>const char * service</dt> 
<dd>non-NULL if this key is specific to a service (e.g. http)</dd> 
<dt>gnutls_digest_algorithm_t hash_algo</dt> 
<dd>The hash algorithm type</dd> 
<dt>const gnutls_datum_t * hash</dt> 
<dd>The raw hash</dd> 
<dt>time_t expiration</dt> 
<dd>The expiration time (use 0 to disable expiration)</dd> 
<dt>unsigned int flags</dt> 
<dd>should be 0 or <b>GNUTLS_SCOMMIT_FLAG_ALLOW_BROKEN</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will store the provided hash commitment to the list of stored public keys. The key with the given hash will be considered valid until the provided expiration time.</p>
<p>The <i>tdb</i> variable if non-null specifies a custom backend for the storage of entries. If it is NULL then the default file backend will be used.</p>
<p>Note that this function is not thread safe with the default backend.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
