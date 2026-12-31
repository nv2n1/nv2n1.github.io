---

title: "gss_get_mic(3)"
name: "gss_get_mic"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gss_get_mic/"
description: "gss_get_mic – API function"
---

<p>gss_get_mic – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gss.h&gt;
OM_uint32 gss_get_mic(OM_uint32 * minor_status, const gss_ctx_id_t context_handle, gss_qop_t qop_req, const gss_buffer_t message_buffer, gss_buffer_t message_token);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>OM_uint32 * minor_status</dt> 
<dd>(Integer, modify) Mechanism specific status code.</dd> 
<dt>const gss_ctx_id_t context_handle</dt> 
<dd>(gss_ctx_id_t, read) Identifies the context on <br/> which the message will be sent.</dd> 
<dt>gss_qop_t qop_req</dt> 
<dd>(gss_qop_t, read, optional) Specifies requested quality <br/> of protection. Callers are encouraged, on portability grounds, <br/> to accept the default quality of protection offered by the chosen <br/> mechanism, which may be requested by specifying GSS_C_QOP_DEFAULT <br/> for this parameter. If an unsupported protection strength is <br/> requested, gss_get_mic will return a major_status of <br/> GSS_S_BAD_QOP.</dd> 
<dt>const gss_buffer_t message_buffer</dt> 
<dd>(buffer, opaque, read) Message to be protected.</dd> 
<dt>gss_buffer_t message_token</dt> 
<dd>(buffer, opaque, modify) Buffer to receive token. The <br/> application must free storage associated with this buffer after <br/> use with a call to <b>gss_release_buffer()</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Generates a cryptographic MIC for the supplied message, and places the MIC in a token for transfer to the peer application. The qop_req parameter allows a choice between several cryptographic algorithms, if supported by the chosen mechanism.</p>
<p>Since some application-level protocols may wish to use tokens emitted by <b>gss_wrap()</b> to provide &quot;secure framing&quot;, implementations must support derivation of MICs from zero-length messages.</p> <h2>RETURN VALUE</h2>
<p>`GSS_S_COMPLETE`: Successful completion.</p>
<p>`GSS_S_CONTEXT_EXPIRED`: The context has already expired.</p>
<p>`GSS_S_NO_CONTEXT`: The context_handle parameter did not identify a valid context.</p>
<p>`GSS_S_BAD_QOP`: The specified QOP is not supported by the mechanism.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-gss@gnu.org&gt;. GNU Generic Security Service home page: http://www.gnu.org/software/gss/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gss</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>gss</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gss</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
