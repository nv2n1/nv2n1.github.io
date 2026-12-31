---

title: "gss_inquire_context(3)"
name: "gss_inquire_context"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gss_inquire_context/"
description: "gss_inquire_context – API function"
---

<p>gss_inquire_context – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gss.h&gt;
OM_uint32 gss_inquire_context(OM_uint32 * minor_status, const gss_ctx_id_t context_handle, gss_name_t * src_name, gss_name_t * targ_name, OM_uint32 * lifetime_rec, gss_OID * mech_type, OM_uint32 * ctx_flags, int * locally_initiated, int * open);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>OM_uint32 * minor_status</dt> 
<dd>(Integer, modify) Mechanism specific status code.</dd> 
<dt>const gss_ctx_id_t context_handle</dt> 
<dd>(gss_ctx_id_t, read) A handle that refers to the <br/> security context.</dd> 
<dt>gss_name_t * src_name</dt> 
<dd>(gss_name_t, modify, optional) The name of the context <br/> initiator. If the context was established using anonymous <br/> authentication, and if the application invoking <br/> gss_inquire_context is the context acceptor, an anonymous name <br/> will be returned. Storage associated with this name must be <br/> freed by the application after use with a call to <br/> <b>gss_release_name()</b>. Specify NULL if not required.</dd> 
<dt>gss_name_t * targ_name</dt> 
<dd>(gss_name_t, modify, optional) The name of the context <br/> acceptor. Storage associated with this name must be freed by the <br/> application after use with a call to <b>gss_release_name()</b>. If the <br/> context acceptor did not authenticate itself, and if the <br/> initiator did not specify a target name in its call to <br/> <b>gss_init_sec_context()</b>, the value GSS_C_NO_NAME will be returned. <br/> Specify NULL if not required.</dd> 
<dt>OM_uint32 * lifetime_rec</dt> 
<dd>(Integer, modify, optional) The number of seconds <br/> for which the context will remain valid. If the context has <br/> expired, this parameter will be set to zero. If the <br/> implementation does not support context expiration, the value <br/> GSS_C_INDEFINITE will be returned. Specify NULL if not required.</dd> 
<dt>gss_OID * mech_type</dt> 
<dd>(gss_OID, modify, optional) The security mechanism <br/> providing the context. The returned OID will be a pointer to <br/> static storage that should be treated as read-only by the <br/> application; in particular the application should not attempt to <br/> free it. Specify NULL if not required.</dd> 
<dt>OM_uint32 * ctx_flags</dt> 
<dd>(bit-mask, modify, optional) Contains various <br/> independent flags, each of which indicates that the context <br/> supports (or is expected to support, if ctx_open is false) a <br/> specific service option. If not needed, specify NULL. Symbolic <br/> names are provided for each flag, and the symbolic names <br/> corresponding to the required flags should be logically-ANDed <br/> with the ret_flags value to test whether a given option is <br/> supported by the context. See below for the flags.</dd> 
<dt>int * locally_initiated</dt> 
<dd>(Boolean, modify) Non-zero if the invoking <br/> application is the context initiator. Specify NULL if not <br/> required.</dd> 
<dt>int * open</dt> 
<dd>(Boolean, modify) Non-zero if the context is fully <br/> established; Zero if a context-establishment token is expected <br/> from the peer application. Specify NULL if not required.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Obtains information about a security context. The caller must already have obtained a handle that refers to the context, although the context need not be fully established.</p>
<p>The `ctx_flags` values:</p>
<p>`GSS_C_DELEG_FLAG`:: - True - Credentials were delegated from the initiator to the acceptor. - False - No credentials were delegated.</p>
<p>`GSS_C_MUTUAL_FLAG`:: - True - The acceptor was authenticated to the initiator. - False - The acceptor did not authenticate itself.</p>
<p>`GSS_C_REPLAY_FLAG`:: - True - replay of protected messages will be detected. - False - replayed messages will not be detected.</p>
<p>`GSS_C_SEQUENCE_FLAG`:: - True - out-of-sequence protected messages will be detected. - False - out-of-sequence messages will not be detected.</p>
<p>`GSS_C_CONF_FLAG`:: - True - Confidentiality service may be invoked by calling gss_wrap routine. - False - No confidentiality service (via gss_wrap) available. gss_wrap will provide message encapsulation, data-origin authentication and integrity services only.</p>
<p>`GSS_C_INTEG_FLAG`:: - True - Integrity service may be invoked by calling either gss_get_mic or gss_wrap routines. - False - Per-message integrity service unavailable.</p>
<p>`GSS_C_ANON_FLAG`:: - True - The initiator's identity will not be revealed to the acceptor. The src_name parameter (if requested) contains an anonymous internal name. - False - The initiator has been authenticated normally.</p>
<p>`GSS_C_PROT_READY_FLAG`:: - True - Protection services (as specified by the states of the GSS_C_CONF_FLAG and GSS_C_INTEG_FLAG) are available for use. - False - Protection services (as specified by the states of the GSS_C_CONF_FLAG and GSS_C_INTEG_FLAG) are available only if the context is fully established (i.e. if the open parameter is non-zero).</p>
<p>`GSS_C_TRANS_FLAG`:: - True - The resultant security context may be transferred to other processes via a call to <b>gss_export_sec_context()</b>. - False - The security context is not transferable.</p> <h2>RETURN VALUE</h2>
<p>`GSS_S_COMPLETE`: Successful completion.</p>
<p>`GSS_S_NO_CONTEXT`: The referenced context could not be accessed.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-gss@gnu.org&gt;. GNU Generic Security Service home page: http://www.gnu.org/software/gss/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gss</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>gss</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gss</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
