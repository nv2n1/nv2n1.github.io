---

title: "gss_init_sec_context(3)"
name: "gss_init_sec_context"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gss_init_sec_context/"
description: "gss_init_sec_context – API function"
---

<p>gss_init_sec_context – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gss.h&gt;
OM_uint32 gss_init_sec_context(OM_uint32 * minor_status, const gss_cred_id_t initiator_cred_handle, gss_ctx_id_t * context_handle, const gss_name_t target_name, const gss_OID mech_type, OM_uint32 req_flags, OM_uint32 time_req, const gss_channel_bindings_t input_chan_bindings, const gss_buffer_t input_token, gss_OID * actual_mech_type, gss_buffer_t output_token, OM_uint32 * ret_flags, OM_uint32 * time_rec);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>OM_uint32 * minor_status</dt> 
<dd>(integer, modify) Mechanism specific status code.</dd> 
<dt>const gss_cred_id_t initiator_cred_handle</dt> 
<dd>(gss_cred_id_t, read, optional) Handle for <br/> credentials claimed. Supply GSS_C_NO_CREDENTIAL to act as a <br/> default initiator principal. If no default initiator is defined, <br/> the function will return GSS_S_NO_CRED.</dd> 
<dt>gss_ctx_id_t * context_handle</dt> 
<dd>(gss_ctx_id_t, read/modify) Context handle for new <br/> context. Supply GSS_C_NO_CONTEXT for first call; use value <br/> returned by first call in continuation calls. Resources <br/> associated with this context-handle must be released by the <br/> application after use with a call to <b>gss_delete_sec_context()</b>.</dd> 
<dt>const gss_name_t target_name</dt> 
<dd>(gss_name_t, read) Name of target.</dd> 
<dt>const gss_OID mech_type</dt> 
<dd>(OID, read, optional) Object ID of desired <br/> mechanism. Supply GSS_C_NO_OID to obtain an implementation <br/> specific default.</dd> 
<dt>OM_uint32 req_flags</dt> 
<dd>(bit-mask, read) Contains various independent flags, <br/> each of which requests that the context support a specific <br/> service option. Symbolic names are provided for each flag, and <br/> the symbolic names corresponding to the required flags should be <br/> logically-ORed together to form the bit-mask value. See below <br/> for the flags.</dd> 
<dt>OM_uint32 time_req</dt> 
<dd>(Integer, read, optional) Desired number of seconds for <br/> which context should remain valid. Supply 0 to request a default <br/> validity period.</dd> 
<dt>const gss_channel_bindings_t input_chan_bindings</dt> 
<dd>(channel bindings, read, optional) <br/> Application-specified bindings. Allows application to securely <br/> bind channel identification information to the security context. <br/> Specify GSS_C_NO_CHANNEL_BINDINGS if channel bindings are not <br/> used.</dd> 
<dt>const gss_buffer_t input_token</dt> 
<dd>(buffer, opaque, read, optional) Token received from <br/> peer application. Supply GSS_C_NO_BUFFER, or a pointer to a <br/> buffer containing the value GSS_C_EMPTY_BUFFER on initial call.</dd> 
<dt>gss_OID * actual_mech_type</dt> 
<dd>(OID, modify, optional) Actual mechanism used. <br/> The OID returned via this parameter will be a pointer to static <br/> storage that should be treated as read-only; In particular the <br/> application should not attempt to free it. Specify NULL if not <br/> required.</dd> 
<dt>gss_buffer_t output_token</dt> 
<dd>(buffer, opaque, modify) Token to be sent to peer <br/> application. If the length field of the returned buffer is zero, <br/> no token need be sent to the peer application. Storage <br/> associated with this buffer must be freed by the application <br/> after use with a call to <b>gss_release_buffer()</b>.</dd> 
<dt>OM_uint32 * ret_flags</dt> 
<dd>(bit-mask, modify, optional) Contains various <br/> independent flags, each of which indicates that the context <br/> supports a specific service option. Specify NULL if not <br/> required. Symbolic names are provided for each flag, and the <br/> symbolic names corresponding to the required flags should be <br/> logically-ANDed with the ret_flags value to test whether a given <br/> option is supported by the context. See below for the flags.</dd> 
<dt>OM_uint32 * time_rec</dt> 
<dd>(Integer, modify, optional) Number of seconds for which <br/> the context will remain valid. If the implementation does not <br/> support context expiration, the value GSS_C_INDEFINITE will be <br/> returned. Specify NULL if not required.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Initiates the establishment of a security context between the application and a remote peer. Initially, the input_token parameter should be specified either as GSS_C_NO_BUFFER, or as a pointer to a gss_buffer_desc object whose length field contains the value zero. The routine may return a output_token which should be transferred to the peer application, where the peer application will present it to gss_accept_sec_context. If no token need be sent, gss_init_sec_context will indicate this by setting the length field of the output_token argument to zero. To complete the context establishment, one or more reply tokens may be required from the peer application; if so, gss_init_sec_context will return a status containing the supplementary information bit GSS_S_CONTINUE_NEEDED. In this case, gss_init_sec_context should be called again when the reply token is received from the peer application, passing the reply token to gss_init_sec_context via the input_token parameters.</p>
<p>Portable applications should be constructed to use the token length and return status to determine whether a token needs to be sent or waited for. Thus a typical portable caller should always invoke gss_init_sec_context within a loop:</p>
<p>--------------------------------------------------- int context_established = 0; gss_ctx_id_t context_hdl = GSS_C_NO_CONTEXT; <br/> ... input_token-&gt;length = 0;</p>
<p>while (!context_established) { <br/> maj_stat = gss_init_sec_context(&amp;min_stat, <br/> cred_hdl, <br/> &amp;context_hdl, <br/> target_name, <br/> desired_mech, <br/> desired_services, <br/> desired_time, <br/> input_bindings, <br/> input_token, <br/> &amp;actual_mech, <br/> output_token, <br/> &amp;actual_services, <br/> &amp;actual_time); <br/> if (GSS_ERROR(maj_stat)) { <br/> report_error(maj_stat, min_stat); <br/> };</p>
<p> <br/> if (output_token-&gt;length != 0) { <br/> send_token_to_peer(output_token); <br/> gss_release_buffer(&amp;min_stat, output_token) <br/> }; <br/> if (GSS_ERROR(maj_stat)) {</p>
<p> <br/> if (context_hdl != GSS_C_NO_CONTEXT) <br/> gss_delete_sec_context(&amp;min_stat, <br/> &amp;context_hdl, <br/> GSS_C_NO_BUFFER); <br/> break; <br/> };</p>
<p> <br/> if (maj_stat &amp; GSS_S_CONTINUE_NEEDED) { <br/> receive_token_from_peer(input_token); <br/> } else { <br/> context_established = 1; <br/> }; }; ---------------------------------------------------</p>
<p>Whenever the routine returns a major status that includes the value GSS_S_CONTINUE_NEEDED, the context is not fully established and the following restrictions apply to the output parameters:</p>
<p>- The value returned via the time_rec parameter is undefined unless the accompanying ret_flags parameter contains the bit GSS_C_PROT_READY_FLAG, indicating that per-message services may be applied in advance of a successful completion status, the value returned via the actual_mech_type parameter is undefined until the routine returns a major status value of GSS_S_COMPLETE.</p>
<p>- The values of the GSS_C_DELEG_FLAG, GSS_C_MUTUAL_FLAG, GSS_C_REPLAY_FLAG, GSS_C_SEQUENCE_FLAG, GSS_C_CONF_FLAG, GSS_C_INTEG_FLAG and GSS_C_ANON_FLAG bits returned via the ret_flags parameter should contain the values that the implementation expects would be valid if context establishment were to succeed. In particular, if the application has requested a service such as delegation or anonymous authentication via the req_flags argument, and such a service is unavailable from the underlying mechanism, gss_init_sec_context should generate a token that will not provide the service, and indicate via the ret_flags argument that the service will not be supported. The application may choose to abort the context establishment by calling gss_delete_sec_context (if it cannot continue in the absence of the service), or it may choose to transmit the token and continue context establishment (if the service was merely desired but not mandatory).</p>
<p>- The values of the GSS_C_PROT_READY_FLAG and GSS_C_TRANS_FLAG bits within ret_flags should indicate the actual state at the time gss_init_sec_context returns, whether or not the context is fully established.</p>
<p>- GSS-API implementations that support per-message protection are encouraged to set the GSS_C_PROT_READY_FLAG in the final ret_flags returned to a caller (i.e. when accompanied by a GSS_S_COMPLETE status code). However, applications should not rely on this behavior as the flag was not defined in Version 1 of the GSS-API. Instead, applications should determine what per-message services are available after a successful context establishment according to the GSS_C_INTEG_FLAG and GSS_C_CONF_FLAG values.</p>
<p>- All other bits within the ret_flags argument should be set to zero.</p>
<p>If the initial call of <b>gss_init_sec_context()</b> fails, the implementation should not create a context object, and should leave the value of the context_handle parameter set to GSS_C_NO_CONTEXT to indicate this. In the event of a failure on a subsequent call, the implementation is permitted to delete the &quot;half-built&quot; security context (in which case it should set the context_handle parameter to GSS_C_NO_CONTEXT), but the preferred behavior is to leave the security context untouched for the application to delete (using gss_delete_sec_context).</p>
<p>During context establishment, the informational status bits GSS_S_OLD_TOKEN and GSS_S_DUPLICATE_TOKEN indicate fatal errors, and GSS-API mechanisms should always return them in association with a routine error of GSS_S_FAILURE. This requirement for pairing did not exist in version 1 of the GSS-API specification, so applications that wish to run over version 1 implementations must special-case these codes.</p>
<p>The `req_flags` values:</p>
<p>`GSS_C_DELEG_FLAG`:: - True - Delegate credentials to remote peer. - False - Don't delegate.</p>
<p>`GSS_C_MUTUAL_FLAG`:: - True - Request that remote peer authenticate itself. - False - Authenticate self to remote peer only.</p>
<p>`GSS_C_REPLAY_FLAG`:: - True - Enable replay detection for messages protected with gss_wrap or gss_get_mic. - False - Don't attempt to detect replayed messages.</p>
<p>`GSS_C_SEQUENCE_FLAG`:: - True - Enable detection of out-of-sequence protected messages. - False - Don't attempt to detect out-of-sequence messages.</p>
<p>`GSS_C_CONF_FLAG`:: - True - Request that confidentiality service be made available (via gss_wrap). - False - No per-message confidentiality service is required.</p>
<p>`GSS_C_INTEG_FLAG`:: - True - Request that integrity service be made available (via gss_wrap or gss_get_mic). - False - No per-message integrity service is required.</p>
<p>`GSS_C_ANON_FLAG`:: - True - Do not reveal the initiator's identity to the acceptor. - False - Authenticate normally.</p>
<p>The `ret_flags` values:</p>
<p>`GSS_C_DELEG_FLAG`:: - True - Credentials were delegated to the remote peer. - False - No credentials were delegated.</p>
<p>`GSS_C_MUTUAL_FLAG`:: - True - The remote peer has authenticated itself. - False - Remote peer has not authenticated itself.</p>
<p>`GSS_C_REPLAY_FLAG`:: - True - replay of protected messages will be detected. - False - replayed messages will not be detected.</p>
<p>`GSS_C_SEQUENCE_FLAG`:: - True - out-of-sequence protected messages will be detected. - False - out-of-sequence messages will not be detected.</p>
<p>`GSS_C_CONF_FLAG`:: - True - Confidentiality service may be invoked by calling gss_wrap routine. - False - No confidentiality service (via gss_wrap) available. gss_wrap will provide message encapsulation, data-origin authentication and integrity services only.</p>
<p>`GSS_C_INTEG_FLAG`:: - True - Integrity service may be invoked by calling either gss_get_mic or gss_wrap routines. - False - Per-message integrity service unavailable.</p>
<p>`GSS_C_ANON_FLAG`:: - True - The initiator's identity has not been revealed, and will not be revealed if any emitted token is passed to the acceptor. - False - The initiator's identity has been or will be authenticated normally.</p>
<p>`GSS_C_PROT_READY_FLAG`:: - True - Protection services (as specified by the states of the GSS_C_CONF_FLAG and GSS_C_INTEG_FLAG) are available for use if the accompanying major status return value is either GSS_S_COMPLETE or GSS_S_CONTINUE_NEEDED. - False - Protection services (as specified by the states of the GSS_C_CONF_FLAG and GSS_C_INTEG_FLAG) are available only if the accompanying major status return value is GSS_S_COMPLETE.</p>
<p>`GSS_C_TRANS_FLAG`:: - True - The resultant security context may be transferred to other processes via a call to <b>gss_export_sec_context()</b>. - False - The security context is not transferable.</p>
<p>All other bits should be set to zero.</p> <h2>RETURN VALUE</h2>
<p>`GSS_S_COMPLETE`: Successful completion.</p>
<p>`GSS_S_CONTINUE_NEEDED`: Indicates that a token from the peer application is required to complete the context, and that gss_init_sec_context must be called again with that token.</p>
<p>`GSS_S_DEFECTIVE_TOKEN`: Indicates that consistency checks performed on the input_token failed.</p>
<p>`GSS_S_DEFECTIVE_CREDENTIAL`: Indicates that consistency checks performed on the credential failed.</p>
<p>`GSS_S_NO_CRED`: The supplied credentials were not valid for context initiation, or the credential handle did not reference any credentials.</p>
<p>`GSS_S_CREDENTIALS_EXPIRED`: The referenced credentials have expired.</p>
<p>`GSS_S_BAD_BINDINGS`: The input_token contains different channel bindings to those specified via the input_chan_bindings parameter.</p>
<p>`GSS_S_BAD_SIG`: The input_token contains an invalid MIC, or a MIC that could not be verified.</p>
<p>`GSS_S_OLD_TOKEN`: The input_token was too old. This is a fatal error during context establishment.</p>
<p>`GSS_S_DUPLICATE_TOKEN`: The input_token is valid, but is a duplicate of a token already processed. This is a fatal error during context establishment.</p>
<p>`GSS_S_NO_CONTEXT`: Indicates that the supplied context handle did not refer to a valid context.</p>
<p>`GSS_S_BAD_NAMETYPE`: The provided target_name parameter contained an invalid or unsupported type of name.</p>
<p>`GSS_S_BAD_NAME`: The provided target_name parameter was ill-formed.</p>
<p>`GSS_S_BAD_MECH`: The specified mechanism is not supported by the provided credential, or is unrecognized by the implementation.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-gss@gnu.org&gt;. GNU Generic Security Service home page: http://www.gnu.org/software/gss/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gss</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>gss</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gss</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
