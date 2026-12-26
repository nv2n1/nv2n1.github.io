---

title: "gnutls_session_channel_binding(3)"
name: "gnutls_session_channel_binding"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_session_channel_binding/"
description: "gnutls_session_channel_binding – API function"
---

<p>gnutls_session_channel_binding – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_session_channel_binding(gnutls_session_t session, gnutls_channel_binding_t cbtype, gnutls_datum_t * cb);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>gnutls_channel_binding_t cbtype</dt> 
<dd>an <b>gnutls_channel_binding_t</b> enumeration type</dd> 
<dt>gnutls_datum_t * cb</dt> 
<dd>output buffer array with data</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Extract given channel binding data of the <i>cbtype</i> (e.g., <b>GNUTLS_CB_TLS_UNIQUE</b>) type.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SUCCESS</b> on success, <b>GNUTLS_E_UNIMPLEMENTED_FEATURE</b> if the <i>cbtype</i> is unsupported, <b>GNUTLS_E_CHANNEL_BINDING_NOT_AVAILABLE</b> if the data is not currently available, or an error code.</p> <h2>SINCE</h2>
<p>2.12.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
