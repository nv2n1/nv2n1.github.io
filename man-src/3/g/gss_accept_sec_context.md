---

title: "gss_accept_sec_context(3)"
name: "gss_accept_sec_context"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gss_accept_sec_context/"
description: "gss_accept_sec_context – API function"
---

<p>gss_accept_sec_context – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gss.h&gt;
OM_uint32 gss_accept_sec_context(OM_uint32 * minor_status, gss_ctx_id_t * context_handle, const gss_cred_id_t acceptor_cred_handle, const gss_buffer_t input_token_buffer, const gss_channel_bindings_t input_chan_bindings, gss_name_t * src_name, gss_OID * mech_type, gss_buffer_t output_token, OM_uint32 * ret_flags, OM_uint32 * time_rec, gss_cred_id_t * delegated_cred_handle);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>OM_uint32 * minor_status</dt> 
<dd>(Integer, modify) Mechanism specific status code.</dd> 
<dt>gss_ctx_id_t * context_handle</dt> 
<dd>(gss_ctx_id_t, read/modify) Context handle for new <br/> context. Supply GSS_C_NO_CONTEXT for first call; use value <br/> returned in subsequent calls. Once <b>gss_accept_sec_context()</b> has <br/> returned a value via this parameter, resources have been assigned <br/> to the corresponding context, and must be freed by the <br/> application after use with a call to <b>gss_delete_sec_context()</b>.</dd> 
<dt>const gss_cred_id_t acceptor_cred_handle</dt> 
<dd>(gss_cred_id_t, read) Credential handle <br/> claimed by context acceptor. Specify GSS_C_NO_CREDENTIAL to <br/> accept the context as a default principal. If <br/> GSS_C_NO_CREDENTIAL is specified, but no default acceptor <br/> principal is defined, GSS_S_NO_CRED will be returned.</dd> 
<dt>const gss_buffer_t input_token_buffer</dt> 
<dd>(buffer, opaque, read) Token obtained from <br/> remote application.</dd> 
<dt>const gss_channel_bindings_t input_chan_bindings</dt> 
<dd>(channel bindings, read, optional) <br/> Application- specified bindings. Allows application to securely <br/> bind channel identification information to the security context. <br/> If channel bindings are not used, specify <br/> GSS_C_NO_CHANNEL_BINDINGS.</dd> 
<dt>gss_name_t * src_name</dt> 
<dd>(gss_name_t, modify, optional) Authenticated name of <br/> context initiator. After use, this name should be deallocated by <br/> passing it to <b>gss_release_name()</b>. If not required, specify NULL.</dd> 
<dt>gss_OID * mech_type</dt> 
<dd>(Object ID, modify, optional) Security mechanism used. <br/> The returned OID value will be a pointer into static storage, and <br/> should be treated as read-only by the caller (in particular, it <br/> does not need to be freed). If not required, specify NULL.</dd> 
<dt>gss_buffer_t output_token</dt> 
<dd>(buffer, opaque, modify) Token to be passed to peer <br/> application. If the length field of the returned token buffer is <br/> 0, then no token need be passed to the peer application. If a <br/> non- zero length field is returned, the associated storage must <br/> be freed after use by the application with a call to <br/> <b>gss_release_buffer()</b>.</dd> 
<dt>OM_uint32 * ret_flags</dt> 
<dd>(bit-mask, modify, optional) Contains various <br/> independent flags, each of which indicates that the context <br/> supports a specific service option. If not needed, specify NULL. <br/> Symbolic names are provided for each flag, and the symbolic names <br/> corresponding to the required flags should be logically-ANDed <br/> with the ret_flags value to test whether a given option is <br/> supported by the context. See below for the flags.</dd> 
<dt>OM_uint32 * time_rec</dt> 
<dd>(Integer, modify, optional) Number of seconds for which <br/> the context will remain valid. Specify NULL if not required.</dd> 
<dt>gss_cred_id_t * delegated_cred_handle</dt> 
<dd>(gss_cred_id_t, modify, optional <br/> credential) Handle for credentials received from context <br/> initiator. Only valid if deleg_flag in ret_flags is true, in <br/> which case an explicit credential handle (i.e. not <br/> GSS_C_NO_CREDENTIAL) will be returned; if deleg_flag is false, <br/> <b>gss_accept_sec_context()</b> will set this parameter to <br/> GSS_C_NO_CREDENTIAL. If a credential handle is returned, the <br/> associated resources must be released by the application after <br/> use with a call to <b>gss_release_cred()</b>. Specify NULL if not <br/> required.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Allows a remotely initiated security context between the application and a remote peer to be established. The routine may return a output_token which should be transferred to the peer application, where the peer application will present it to gss_init_sec_context. If no token need be sent, gss_accept_sec_context will indicate this by setting the length field of the output_token argument to zero. To complete the context establishment, one or more reply tokens may be required from the peer application; if so, gss_accept_sec_context will return a status flag of GSS_S_CONTINUE_NEEDED, in which case it should be called again when the reply token is received from the peer application, passing the token to gss_accept_sec_context via the input_token parameters.</p>
<p>Portable applications should be constructed to use the token length and return status to determine whether a token needs to be sent or waited for. Thus a typical portable caller should always invoke gss_accept_sec_context within a loop:</p>
<p>--------------------------------------------------- gss_ctx_id_t context_hdl = GSS_C_NO_CONTEXT;</p>
<p>do { <br/> receive_token_from_peer(input_token); <br/> maj_stat = gss_accept_sec_context(&amp;min_stat, <br/> &amp;context_hdl, <br/> cred_hdl, <br/> input_token, <br/> input_bindings, <br/> &amp;client_name, <br/> &amp;mech_type, <br/> output_token, <br/> &amp;ret_flags, <br/> &amp;time_rec, <br/> &amp;deleg_cred); <br/> if (GSS_ERROR(maj_stat)) { <br/> report_error(maj_stat, min_stat); <br/> }; <br/> if (output_token-&gt;length != 0) { <br/> send_token_to_peer(output_token);</p>
<p> <br/> gss_release_buffer(&amp;min_stat, output_token); <br/> }; <br/> if (GSS_ERROR(maj_stat)) { <br/> if (context_hdl != GSS_C_NO_CONTEXT) <br/> gss_delete_sec_context(&amp;min_stat, <br/> &amp;context_hdl, <br/> GSS_C_NO_BUFFER); <br/> break; <br/> }; } while (maj_stat &amp; GSS_S_CONTINUE_NEEDED); ---------------------------------------------------</p>

<p>Whenever the routine returns a major status that includes the value GSS_S_CONTINUE_NEEDED, the context is not fully established and the following restrictions apply to the output parameters:</p>
<p>The value returned via the time_rec parameter is undefined Unless the accompanying ret_flags parameter contains the bit GSS_C_PROT_READY_FLAG, indicating that per-message services may be applied in advance of a successful completion status, the value returned via the mech_type parameter may be undefined until the routine returns a major status value of GSS_S_COMPLETE.</p>
<p>The values of the GSS_C_DELEG_FLAG, GSS_C_MUTUAL_FLAG,GSS_C_REPLAY_FLAG, GSS_C_SEQUENCE_FLAG, GSS_C_CONF_FLAG,GSS_C_INTEG_FLAG and GSS_C_ANON_FLAG bits returned via the ret_flags parameter should contain the values that the implementation expects would be valid if context establishment were to succeed.</p>
<p>The values of the GSS_C_PROT_READY_FLAG and GSS_C_TRANS_FLAG bits within ret_flags should indicate the actual state at the time gss_accept_sec_context returns, whether or not the context is fully established.</p>
<p>Although this requires that GSS-API implementations set the GSS_C_PROT_READY_FLAG in the final ret_flags returned to a caller (i.e. when accompanied by a GSS_S_COMPLETE status code), applications should not rely on this behavior as the flag was not defined in Version 1 of the GSS-API. Instead, applications should be prepared to use per-message services after a successful context establishment, according to the GSS_C_INTEG_FLAG and GSS_C_CONF_FLAG values.</p>
<p>All other bits within the ret_flags argument should be set to zero. While the routine returns GSS_S_CONTINUE_NEEDED, the values returned via the ret_flags argument indicate the services that the implementation expects to be available from the established context.</p>
<p>If the initial call of <b>gss_accept_sec_context()</b> fails, the implementation should not create a context object, and should leave the value of the context_handle parameter set to GSS_C_NO_CONTEXT to indicate this. In the event of a failure on a subsequent call, the implementation is permitted to delete the &quot;half-built&quot; security context (in which case it should set the context_handle parameter to GSS_C_NO_CONTEXT), but the preferred behavior is to leave the security context (and the context_handle parameter) untouched for the application to delete (using gss_delete_sec_context).</p>
<p>During context establishment, the informational status bits GSS_S_OLD_TOKEN and GSS_S_DUPLICATE_TOKEN indicate fatal errors, and GSS-API mechanisms should always return them in association with a routine error of GSS_S_FAILURE. This requirement for pairing did not exist in version 1 of the GSS-API specification, so applications that wish to run over version 1 implementations must special-case these codes.</p>
<p>The `ret_flags` values:</p>
<p>`GSS_C_DELEG_FLAG`:: - True - Delegated credentials are available via the delegated_cred_handle parameter. - False - No credentials were delegated.</p>
<p>`GSS_C_MUTUAL_FLAG`:: - True - Remote peer asked for mutual authentication. - False - Remote peer did not ask for mutual authentication.</p>
<p>`GSS_C_REPLAY_FLAG`:: - True - replay of protected messages will be detected. - False - replayed messages will not be detected.</p>
<p>`GSS_C_SEQUENCE_FLAG`:: - True - out-of-sequence protected messages will be detected. - False - out-of-sequence messages will not be detected.</p>
<p>`GSS_C_CONF_FLAG`:: - True - Confidentiality service may be invoked by calling the gss_wrap routine. - False - No confidentiality service (via gss_wrap) available. gss_wrap will provide message encapsulation, data-origin authentication and integrity services only.</p>
<p>`GSS_C_INTEG_FLAG`:: - True - Integrity service may be invoked by calling either gss_get_mic or gss_wrap routines. - False - Per-message integrity service unavailable.</p>
<p>`GSS_C_ANON_FLAG`:: - True - The initiator does not wish to be authenticated; the src_name parameter (if requested) contains an anonymous internal name. - False - The initiator has been authenticated normally.</p>
<p>`GSS_C_PROT_READY_FLAG`:: - True - Protection services (as specified by the states of the GSS_C_CONF_FLAG and GSS_C_INTEG_FLAG) are available if the accompanying major status return value is either GSS_S_COMPLETE or GSS_S_CONTINUE_NEEDED. - False - Protection services (as specified by the states of the GSS_C_CONF_FLAG and GSS_C_INTEG_FLAG) are available only if the accompanying major status return value is GSS_S_COMPLETE.</p>
<p>`GSS_C_TRANS_FLAG`:: - True - The resultant security context may be transferred to other processes via a call to <b>gss_export_sec_context()</b>. - False - The security context is not transferable.</p>
<p>All other bits should be set to zero.</p> <h2>RETURN VALUE</h2>
<p>`GSS_S_CONTINUE_NEEDED`: Indicates that a token from the peer application is required to complete the context, and that gss_accept_sec_context must be called again with that token.</p>
<p>`GSS_S_DEFECTIVE_TOKEN`: Indicates that consistency checks performed on the input_token failed.</p>
<p>`GSS_S_DEFECTIVE_CREDENTIAL`: Indicates that consistency checks performed on the credential failed.</p>
<p>`GSS_S_NO_CRED`: The supplied credentials were not valid for context acceptance, or the credential handle did not reference any credentials.</p>
<p>`GSS_S_CREDENTIALS_EXPIRED`: The referenced credentials have expired.</p>
<p>`GSS_S_BAD_BINDINGS`: The input_token contains different channel bindings to those specified via the input_chan_bindings parameter.</p>
<p>`GSS_S_NO_CONTEXT`: Indicates that the supplied context handle did not refer to a valid context.</p>
<p>`GSS_S_BAD_SIG`: The input_token contains an invalid MIC.</p>
<p>`GSS_S_OLD_TOKEN`: The input_token was too old. This is a fatal error during context establishment.</p>
<p>`GSS_S_DUPLICATE_TOKEN`: The input_token is valid, but is a duplicate of a token already processed. This is a fatal error during context establishment.</p>
<p>`GSS_S_BAD_MECH`: The received token specified a mechanism that is not supported by the implementation or the provided credential.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-gss@gnu.org&gt;. GNU Generic Security Service home page: http://www.gnu.org/software/gss/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gss</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>gss</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gss</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
