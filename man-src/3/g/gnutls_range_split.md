---

title: "gnutls_range_split(3)"
name: "gnutls_range_split"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_range_split/"
description: "gnutls_range_split – API function"
---

<p>gnutls_range_split – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_range_split(gnutls_session_t session, const gnutls_range_st * orig, gnutls_range_st * next, gnutls_range_st * remainder);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type</dd> 
<dt>const gnutls_range_st * orig</dt> 
<dd>is the original range provided by the user</dd> 
<dt>gnutls_range_st * next</dt> 
<dd>is the returned range that can be conveyed in a TLS record</dd> 
<dt>gnutls_range_st * remainder</dt> 
<dd>is the returned remaining range</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function should be used when it is required to hide the length of very long data that cannot be directly provided to <b>gnutls_record_send_range()</b>. In that case this function should be called with the desired length hiding range in <i>orig</i> . The returned <i>next</i> value should then be used in the next call to <b>gnutls_record_send_range()</b> with the partial data. That process should be repeated until <i>remainder</i> is (0,0).</p> <h2>RETURNS</h2>
<p>0 in case splitting succeeds, non zero in case of error. Note that <i>orig</i> is not changed, while the values of <i>next</i> and <i>remainder</i> are modified to store the resulting values.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
