---

title: "gnutls_tdb_set_verify_func(3)"
name: "gnutls_tdb_set_verify_func"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_tdb_set_verify_func/"
description: "gnutls_tdb_set_verify_func – API function"
---

<p>gnutls_tdb_set_verify_func – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
void gnutls_tdb_set_verify_func(gnutls_tdb_t tdb, gnutls_tdb_verify_func verify);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_tdb_t tdb</dt> 
<dd>The trust storage</dd> 
<dt>gnutls_tdb_verify_func verify</dt> 
<dd>The verification function</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will associate a retrieval function with the trust storage structure. The function is of the following form.</p>
<p>int gnutls_tdb_verify_func(const char* db_name, const char* host, const char* service, const gnutls_datum_t* pubkey);</p>
<p>The verify function should return zero on a match, <b>GNUTLS_E_CERTIFICATE_KEY_MISMATCH</b> if there is a mismatch and any other negative error code otherwise.</p>
<p>The <i>db_name</i> should be used to pass any private data to this function.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
