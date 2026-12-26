---

title: "gnutls_sign_algorithm_get_requested(3)"
name: "gnutls_sign_algorithm_get_requested"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_sign_algorithm_get_requested/"
description: "gnutls_sign_algorithm_get_requested – API function"
---

<p>gnutls_sign_algorithm_get_requested – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_sign_algorithm_get_requested(gnutls_session_t session, size_t indx, gnutls_sign_algorithm_t * algo);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>size_t indx</dt> 
<dd>is an index of the signature algorithm to return</dd> 
<dt>gnutls_sign_algorithm_t * algo</dt> 
<dd>the returned certificate type will be stored there</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Returns the signature algorithm specified by index that was requested by the peer. If the specified index has no data available this function returns <b>GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE</b>. If the negotiated TLS version does not support signature algorithms then <b>GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE</b> will be returned even for the first index. The first index is 0.</p>
<p>This function is useful in the certificate callback functions to assist in selecting the correct certificate.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise an error code is returned.</p> <h2>SINCE</h2>
<p>2.10.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
