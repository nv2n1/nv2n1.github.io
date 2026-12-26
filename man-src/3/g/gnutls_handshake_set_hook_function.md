---

title: "gnutls_handshake_set_hook_function(3)"
name: "gnutls_handshake_set_hook_function"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_handshake_set_hook_function/"
description: "gnutls_handshake_set_hook_function – API function"
---

<p>gnutls_handshake_set_hook_function – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
void gnutls_handshake_set_hook_function(gnutls_session_t session, unsigned int htype, int when, gnutls_handshake_hook_func func);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type</dd> 
<dt>unsigned int htype</dt> 
<dd>the <b>gnutls_handshake_description_t</b> of the message to hook at</dd> 
<dt>int when</dt> 
<dd><b>GNUTLS_HOOK_</b>* depending on when the hook function should be called</dd> 
<dt>gnutls_handshake_hook_func func</dt> 
<dd>is the function to be called</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will set a callback to be called after or before the specified handshake message has been received or generated. This is a generalization of <b>gnutls_handshake_set_post_client_hello_function()</b>.</p>
<p>To call the hook function prior to the message being generated or processed use <b>GNUTLS_HOOK_PRE</b> as <i>when</i> parameter, <b>GNUTLS_HOOK_POST</b> to call after, and <b>GNUTLS_HOOK_BOTH</b> for both cases.</p>
<p>This callback must return 0 on success or a gnutls error code to terminate the handshake.</p>
<p>To hook at all handshake messages use an <i>htype</i> of <b>GNUTLS_HANDSHAKE_ANY</b>.</p> <h2>WARNING</h2>
<p>You should not use this function to terminate the handshake based on client input unless you know what you are doing. Before the handshake is finished there is no way to know if there is a man-in-the-middle attack being performed.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
