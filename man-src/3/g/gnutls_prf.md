---

title: "gnutls_prf(3)"
name: "gnutls_prf"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_prf/"
description: "gnutls_prf – API function"
---

<p>gnutls_prf – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_prf(gnutls_session_t session, size_t label_size, const char * label, int server_random_first, size_t extra_size, const char * extra, size_t outsize, char * out);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>size_t label_size</dt> 
<dd>length of the <i>label</i> variable.</dd> 
<dt>const char * label</dt> 
<dd>label used in PRF computation, typically a short string.</dd> 
<dt>int server_random_first</dt> 
<dd>non-zero if server random field should be first in seed</dd> 
<dt>size_t extra_size</dt> 
<dd>length of the <i>extra</i> variable.</dd> 
<dt>const char * extra</dt> 
<dd>optional extra data to seed the PRF with.</dd> 
<dt>size_t outsize</dt> 
<dd>size of pre-allocated output buffer to hold the output.</dd> 
<dt>char * out</dt> 
<dd>pre-allocated buffer to hold the generated data.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Applies the TLS Pseudo-Random-Function (PRF) on the master secret and the provided data, seeded with the client and server random fields. For the key expansion specified in RFC5705 see <b>gnutls_prf_rfc5705()</b>.</p>
<p>The <i>label</i> variable usually contains a string denoting the purpose for the generated data. The <i>server_random_first</i> indicates whether the client random field or the server random field should be first in the seed. Non-zero indicates that the server random field is first, 0 that the client random field is first.</p>
<p>The <i>extra</i> variable can be used to add more data to the seed, after the random variables. It can be used to make sure the generated output is strongly connected to some additional data (e.g., a string used in user authentication).</p>
<p>The output is placed in <i>out</i> , which must be pre-allocated.</p> <h2>NOTE</h2>
<p>This function produces identical output with <b>gnutls_prf_rfc5705()</b> when <i>server_random_first</i> is set to 0 and <i>extra</i> is <b>NULL</b>. Under TLS1.3 this function will only operate when these conditions are true, or otherwise return <b>GNUTLS_E_INVALID_REQUEST</b>.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SUCCESS</b> on success, or an error code.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
