---

title: "gnutls_priority_get_cipher_suite_index(3)"
name: "gnutls_priority_get_cipher_suite_index"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_priority_get_cipher_suite_index/"
description: "gnutls_priority_get_cipher_suite_index – API function"
---

<p>gnutls_priority_get_cipher_suite_index – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_priority_get_cipher_suite_index(gnutls_priority_t pcache, unsigned int idx, unsigned int * sidx);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_priority_t pcache</dt> 
<dd>is a <b>gnutls_priority_t</b> type.</dd> 
<dt>unsigned int idx</dt> 
<dd>is an index number.</dd> 
<dt>unsigned int * sidx</dt> 
<dd>internal index of cipher suite to get information about.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Provides the internal ciphersuite index to be used with <b>gnutls_cipher_suite_info()</b>. The index <i>idx</i> provided is an index kept at the priorities structure. It might be that a valid priorities index does not correspond to a ciphersuite and in that case <b>GNUTLS_E_UNKNOWN_CIPHER_SUITE</b> will be returned. Once the last available index is crossed then <b>GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE</b> will be returned.</p> <h2>RETURNS</h2>
<p>On success it returns <b>GNUTLS_E_SUCCESS</b> (0), or a negative error value otherwise.</p> <h2>SINCE</h2>
<p>3.0.9</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
