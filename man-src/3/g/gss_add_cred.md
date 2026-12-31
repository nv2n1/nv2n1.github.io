---

title: "gss_add_cred(3)"
name: "gss_add_cred"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gss_add_cred/"
description: "gss_add_cred – API function"
---

<p>gss_add_cred – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gss.h&gt;
OM_uint32 gss_add_cred(OM_uint32 * minor_status, const gss_cred_id_t input_cred_handle, const gss_name_t desired_name, const gss_OID desired_mech, gss_cred_usage_t cred_usage, OM_uint32 initiator_time_req, OM_uint32 acceptor_time_req, gss_cred_id_t * output_cred_handle, gss_OID_set * actual_mechs, OM_uint32 * initiator_time_rec, OM_uint32 * acceptor_time_rec);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>OM_uint32 * minor_status</dt> 
<dd>(integer, modify) Mechanism specific status code.</dd> 
<dt>const gss_cred_id_t input_cred_handle</dt> 
<dd>(gss_cred_id_t, read, optional) The credential <br/> to which a credential-element will be added. If <br/> GSS_C_NO_CREDENTIAL is specified, the routine will compose the <br/> new credential based on default behavior (see text). <br/> Note that, while the credential-handle is not modified by <br/> <b>gss_add_cred()</b>, the underlying credential will be modified if <br/> output_credential_handle is NULL.</dd> 
<dt>const gss_name_t desired_name</dt> 
<dd>(gss_name_t, read.) Name of principal whose <br/> credential should be acquired.</dd> 
<dt>const gss_OID desired_mech</dt> 
<dd>(Object ID, read) Underlying security mechanism with <br/> which the credential may be used.</dd> 
<dt>gss_cred_usage_t cred_usage</dt> 
<dd>(gss_cred_usage_t, read) GSS_C_BOTH - Credential may <br/> be used either to initiate or accept security contexts. <br/> GSS_C_INITIATE - Credential will only be used to initiate <br/> security contexts. GSS_C_ACCEPT - Credential will only be used <br/> to accept security contexts.</dd> 
<dt>OM_uint32 initiator_time_req</dt> 
<dd>(Integer, read, optional) number of seconds <br/> that the credential should remain valid for initiating security <br/> contexts. This argument is ignored if the composed credentials <br/> are of type GSS_C_ACCEPT. Specify GSS_C_INDEFINITE to request <br/> that the credentials have the maximum permitted initiator <br/> lifetime.</dd> 
<dt>OM_uint32 acceptor_time_req</dt> 
<dd>(Integer, read, optional) number of seconds <br/> that the credential should remain valid for accepting security <br/> contexts. This argument is ignored if the composed credentials <br/> are of type GSS_C_INITIATE. Specify GSS_C_INDEFINITE to request <br/> that the credentials have the maximum permitted initiator <br/> lifetime.</dd> 
<dt>gss_cred_id_t * output_cred_handle</dt> 
<dd>(gss_cred_id_t, modify, optional) The returned <br/> credential handle, containing the new credential-element and all <br/> the credential-elements from input_cred_handle. If a valid <br/> pointer to a gss_cred_id_t is supplied for this parameter, <br/> gss_add_cred creates a new credential handle containing all <br/> credential-elements from the input_cred_handle and the newly <br/> acquired credential-element; if NULL is specified for this <br/> parameter, the newly acquired credential-element will be added to <br/> the credential identified by input_cred_handle. The resources <br/> associated with any credential handle returned via this parameter <br/> must be released by the application after use with a call to <br/> <b>gss_release_cred()</b>.</dd> 
<dt>gss_OID_set * actual_mechs</dt> 
<dd>(Set of Object IDs, modify, optional) The complete <br/> set of mechanisms for which the new credential is valid. Storage <br/> for the returned OID-set must be freed by the application after <br/> use with a call to <b>gss_release_oid_set()</b>. Specify NULL if not <br/> required.</dd> 
<dt>OM_uint32 * initiator_time_rec</dt> 
<dd>(Integer, modify, optional) Actual number of <br/> seconds for which the returned credentials will remain valid for <br/> initiating contexts using the specified mechanism. If the <br/> implementation or mechanism does not support expiration of <br/> credentials, the value GSS_C_INDEFINITE will be returned. Specify <br/> NULL if not required</dd> 
<dt>OM_uint32 * acceptor_time_rec</dt> 
<dd>(Integer, modify, optional) Actual number of <br/> seconds for which the returned credentials will remain valid for <br/> accepting security contexts using the specified mechanism. If <br/> the implementation or mechanism does not support expiration of <br/> credentials, the value GSS_C_INDEFINITE will be returned. Specify <br/> NULL if not required</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Adds a credential-element to a credential. The credential-element is identified by the name of the principal to which it refers. GSS-API implementations must impose a local access-control policy on callers of this routine to prevent unauthorized callers from acquiring credential-elements to which they are not entitled. This routine is not intended to provide a &quot;login to the network&quot; function, as such a function would involve the creation of new mechanism-specific authentication data, rather than merely acquiring a GSS-API handle to existing data. Such functions, if required, should be defined in implementation-specific extensions to the API.</p>
<p>If desired_name is GSS_C_NO_NAME, the call is interpreted as a request to add a credential element that will invoke default behavior when passed to <b>gss_init_sec_context()</b> (if cred_usage is GSS_C_INITIATE or GSS_C_BOTH) or <b>gss_accept_sec_context()</b> (if cred_usage is GSS_C_ACCEPT or GSS_C_BOTH).</p>
<p>This routine is expected to be used primarily by context acceptors, since implementations are likely to provide mechanism-specific ways of obtaining GSS-API initiator credentials from the system login process. Some implementations may therefore not support the acquisition of GSS_C_INITIATE or GSS_C_BOTH credentials via gss_acquire_cred for any name other than GSS_C_NO_NAME, or a name produced by applying either gss_inquire_cred to a valid credential, or gss_inquire_context to an active context.</p>
<p>If credential acquisition is time-consuming for a mechanism, the mechanism may choose to delay the actual acquisition until the credential is required (e.g. by gss_init_sec_context or gss_accept_sec_context). Such mechanism-specific implementation decisions should be invisible to the calling application; thus a call of gss_inquire_cred immediately following the call of gss_add_cred must return valid credential data, and may therefore incur the overhead of a deferred credential acquisition.</p>
<p>This routine can be used to either compose a new credential containing all credential-elements of the original in addition to the newly-acquire credential-element, or to add the new credential- element to an existing credential. If NULL is specified for the output_cred_handle parameter argument, the new credential-element will be added to the credential identified by input_cred_handle; if a valid pointer is specified for the output_cred_handle parameter, a new credential handle will be created.</p>
<p>If GSS_C_NO_CREDENTIAL is specified as the input_cred_handle, gss_add_cred will compose a credential (and set the output_cred_handle parameter accordingly) based on default behavior. That is, the call will have the same effect as if the application had first made a call to <b>gss_acquire_cred()</b>, specifying the same usage and passing GSS_C_NO_NAME as the desired_name parameter to obtain an explicit credential handle embodying default behavior, passed this credential handle to <b>gss_add_cred()</b>, and finally called <b>gss_release_cred()</b> on the first credential handle.</p>
<p>If GSS_C_NO_CREDENTIAL is specified as the input_cred_handle parameter, a non-NULL output_cred_handle must be supplied.</p> <h2>RETURN VALUE</h2>
<p>`GSS_S_COMPLETE`: Successful completion.</p>
<p>`GSS_S_BAD_MECH`: Unavailable mechanism requested.</p>
<p>`GSS_S_BAD_NAMETYPE`: Type contained within desired_name parameter is not supported.</p>
<p>`GSS_S_BAD_NAME`: Value supplied for desired_name parameter is ill-formed.</p>
<p>`GSS_S_DUPLICATE_ELEMENT`: The credential already contains an element for the requested mechanism with overlapping usage and validity period.</p>
<p>`GSS_S_CREDENTIALS_EXPIRED`: The required credentials could not be added because they have expired.</p>
<p>`GSS_S_NO_CRED`: No credentials were found for the specified name.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-gss@gnu.org&gt;. GNU Generic Security Service home page: http://www.gnu.org/software/gss/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gss</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>gss</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gss</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
