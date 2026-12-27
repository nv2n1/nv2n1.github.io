---
title: "gnutls_prf_early(3)"
name: "gnutls_prf_early"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_prf_early/"
description: "gnutls_prf_early – API function"
---

<p>gnutls_prf_early – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_prf_early(gnutls_session_t session, size_t label_size, const char * label, size_t context_size, const char * context, size_t outsize, char * out);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>size_t label_size</dt> 
<dd>length of the <i>label</i> variable.</dd> 
<dt>const char * label</dt> 
<dd>label used in PRF computation, typically a short string.</dd> 
<dt>size_t context_size</dt> 
<dd>length of the <i>extra</i> variable.</dd> 
<dt>const char * context</dt> 
<dd>optional extra data to seed the PRF with.</dd> 
<dt>size_t outsize</dt> 
<dd>size of pre-allocated output buffer to hold the output.</dd> 
<dt>char * out</dt> 
<dd>pre-allocated buffer to hold the generated data.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function is similar to <b>gnutls_prf_rfc5705()</b>, but only works in TLS 1.3 or later to export early keying material.</p>
<p>Note that the keying material is only available after the ClientHello message is processed and before the application traffic keys are established. Therefore this function shall be called in a handshake hook function for <b>GNUTLS_HANDSHAKE_CLIENT_HELLO</b>.</p>
<p>The <i>label</i> variable usually contains a string denoting the purpose for the generated data.</p>
<p>The <i>context</i> variable can be used to add more data to the seed, after the random variables. It can be used to make sure the generated output is strongly connected to some additional data (e.g., a string used in user authentication).</p>
<p>The output is placed in <i>out</i> , which must be pre-allocated.</p>
<p>Note that, to provide the RFC5705 context, the <i>context</i> variable must be non-null.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SUCCESS</b> on success, or an error code.</p> <h2>SINCE</h2>
<p>3.6.8</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
