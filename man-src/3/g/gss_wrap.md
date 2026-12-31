---

title: "gss_wrap(3)"
name: "gss_wrap"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gss_wrap/"
description: "gss_wrap – API function"
---

<p>gss_wrap – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gss.h&gt;
OM_uint32 gss_wrap(OM_uint32 * minor_status, const gss_ctx_id_t context_handle, int conf_req_flag, gss_qop_t qop_req, const gss_buffer_t input_message_buffer, int * conf_state, gss_buffer_t output_message_buffer);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>OM_uint32 * minor_status</dt> 
<dd>(Integer, modify) Mechanism specific status code.</dd> 
<dt>const gss_ctx_id_t context_handle</dt> 
<dd>(gss_ctx_id_t, read) Identifies the context on <br/> which the message will be sent.</dd> 
<dt>int conf_req_flag</dt> 
<dd>(boolean, read) Non-zero - Both confidentiality and <br/> integrity services are requested. Zero - Only integrity service is <br/> requested.</dd> 
<dt>gss_qop_t qop_req</dt> 
<dd>(gss_qop_t, read, optional) Specifies required quality of <br/> protection. A mechanism-specific default may be requested by <br/> setting qop_req to GSS_C_QOP_DEFAULT. If an unsupported <br/> protection strength is requested, gss_wrap will return a <br/> major_status of GSS_S_BAD_QOP.</dd> 
<dt>const gss_buffer_t input_message_buffer</dt> 
<dd>(buffer, opaque, read) Message to be <br/> protected.</dd> 
<dt>int * conf_state</dt> 
<dd>(boolean, modify, optional) Non-zero - <br/> Confidentiality, data origin authentication and integrity <br/> services have been applied. Zero - Integrity and data origin <br/> services only has been applied. Specify NULL if not required.</dd> 
<dt>gss_buffer_t output_message_buffer</dt> 
<dd>(buffer, opaque, modify) Buffer to receive <br/> protected message. Storage associated with this message must be <br/> freed by the application after use with a call to <br/> <b>gss_release_buffer()</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Attaches a cryptographic MIC and optionally encrypts the specified input_message. The output_message contains both the MIC and the message. The qop_req parameter allows a choice between several cryptographic algorithms, if supported by the chosen mechanism.</p>
<p>Since some application-level protocols may wish to use tokens emitted by <b>gss_wrap()</b> to provide &quot;secure framing&quot;, implementations must support the wrapping of zero-length messages.</p> <h2>RETURN VALUE</h2>
<p>`GSS_S_COMPLETE`: Successful completion.</p>
<p>`GSS_S_CONTEXT_EXPIRED`: The context has already expired.</p>
<p>`GSS_S_NO_CONTEXT`: The context_handle parameter did not identify a <br/> valid context.</p>
<p>`GSS_S_BAD_QOP`: The specified QOP is not supported by the mechanism.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-gss@gnu.org&gt;. GNU Generic Security Service home page: http://www.gnu.org/software/gss/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gss</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>gss</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gss</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
