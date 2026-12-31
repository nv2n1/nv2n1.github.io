---

title: "gss_unwrap(3)"
name: "gss_unwrap"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gss_unwrap/"
description: "gss_unwrap – API function"
---

<p>gss_unwrap – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gss.h&gt;
OM_uint32 gss_unwrap(OM_uint32 * minor_status, const gss_ctx_id_t context_handle, const gss_buffer_t input_message_buffer, gss_buffer_t output_message_buffer, int * conf_state, gss_qop_t * qop_state);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>OM_uint32 * minor_status</dt> 
<dd>(Integer, modify) Mechanism specific status code.</dd> 
<dt>const gss_ctx_id_t context_handle</dt> 
<dd>(gss_ctx_id_t, read) Identifies the context on <br/> which the message arrived.</dd> 
<dt>const gss_buffer_t input_message_buffer</dt> 
<dd>(buffer, opaque, read) Protected message.</dd> 
<dt>gss_buffer_t output_message_buffer</dt> 
<dd>(buffer, opaque, modify) Buffer to receive <br/> unwrapped message. Storage associated with this buffer must be <br/> freed by the application after use use with a call to <br/> <b>gss_release_buffer()</b>.</dd> 
<dt>int * conf_state</dt> 
<dd>(boolean, modify, optional) Non-zero - Confidentiality <br/> and integrity protection were used. Zero - Integrity service only <br/> was used. Specify NULL if not required.</dd> 
<dt>gss_qop_t * qop_state</dt> 
<dd>(gss_qop_t, modify, optional) Quality of protection <br/> provided. Specify NULL if not required.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Converts a message previously protected by gss_wrap back to a usable form, verifying the embedded MIC. The conf_state parameter indicates whether the message was encrypted; the qop_state parameter indicates the strength of protection that was used to provide the confidentiality and integrity services.</p>
<p>Since some application-level protocols may wish to use tokens emitted by <b>gss_wrap()</b> to provide &quot;secure framing&quot;, implementations must support the wrapping and unwrapping of zero-length messages.</p> <h2>RETURN VALUE</h2>
<p>`GSS_S_COMPLETE`: Successful completion.</p>
<p>`GSS_S_DEFECTIVE_TOKEN`: The token failed consistency checks.</p>
<p>`GSS_S_BAD_SIG`: The MIC was incorrect.</p>
<p>`GSS_S_DUPLICATE_TOKEN`: The token was valid, and contained a <br/> correct MIC for the message, but it had already been processed.</p>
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
