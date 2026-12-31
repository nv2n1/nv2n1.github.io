---

title: "gss_verify_mic(3)"
name: "gss_verify_mic"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gss_verify_mic/"
description: "gss_verify_mic – API function"
---

<p>gss_verify_mic – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gss.h&gt;
OM_uint32 gss_verify_mic(OM_uint32 * minor_status, const gss_ctx_id_t context_handle, const gss_buffer_t message_buffer, const gss_buffer_t token_buffer, gss_qop_t * qop_state);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>OM_uint32 * minor_status</dt> 
<dd>(Integer, modify) Mechanism specific status code.</dd> 
<dt>const gss_ctx_id_t context_handle</dt> 
<dd>(gss_ctx_id_t, read) Identifies the context on <br/> which the message arrived.</dd> 
<dt>const gss_buffer_t message_buffer</dt> 
<dd>(buffer, opaque, read) Message to be verified.</dd> 
<dt>const gss_buffer_t token_buffer</dt> 
<dd>(buffer, opaque, read) Token associated with <br/> message.</dd> 
<dt>gss_qop_t * qop_state</dt> 
<dd>(gss_qop_t, modify, optional) Quality of protection <br/> gained from MIC Specify NULL if not required.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Verifies that a cryptographic MIC, contained in the token parameter, fits the supplied message. The qop_state parameter allows a message recipient to determine the strength of protection that was applied to the message.</p>
<p>Since some application-level protocols may wish to use tokens emitted by <b>gss_wrap()</b> to provide &quot;secure framing&quot;, implementations must support the calculation and verification of MICs over zero-length messages.</p> <h2>RETURN VALUE</h2>
<p>`GSS_S_COMPLETE`: Successful completion.</p>
<p>`GSS_S_DEFECTIVE_TOKEN`: The token failed consistency checks.</p>
<p>`GSS_S_BAD_SIG`: The MIC was incorrect.</p>
<p>`GSS_S_DUPLICATE_TOKEN`: The token was valid, and contained a correct MIC for the message, but it had already been processed.</p>
<p>`GSS_S_OLD_TOKEN`: The token was valid, and contained a correct MIC for the message, but it is too old to check for duplication.</p>
<p>`GSS_S_UNSEQ_TOKEN`: The token was valid, and contained a correct MIC for the message, but has been verified out of sequence; a later token has already been received.</p>
<p>`GSS_S_GAP_TOKEN`: The token was valid, and contained a correct MIC for the message, but has been verified out of sequence; an earlier expected token has not yet been received.</p>
<p>`GSS_S_CONTEXT_EXPIRED`: The context has already expired.</p>
<p>`GSS_S_NO_CONTEXT`: The context_handle parameter did not identify a valid context.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-gss@gnu.org&gt;. GNU Generic Security Service home page: http://www.gnu.org/software/gss/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gss</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>gss</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gss</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
