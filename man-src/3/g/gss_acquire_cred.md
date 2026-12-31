---

title: "gss_acquire_cred(3)"
name: "gss_acquire_cred"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gss_acquire_cred/"
description: "gss_acquire_cred – API function"
---

<p>gss_acquire_cred – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gss.h&gt;
OM_uint32 gss_acquire_cred(OM_uint32 * minor_status, const gss_name_t desired_name, OM_uint32 time_req, const gss_OID_set desired_mechs, gss_cred_usage_t cred_usage, gss_cred_id_t * output_cred_handle, gss_OID_set * actual_mechs, OM_uint32 * time_rec);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>OM_uint32 * minor_status</dt> 
<dd>(integer, modify) Mechanism specific status code.</dd> 
<dt>const gss_name_t desired_name</dt> 
<dd>(gss_name_t, read) Name of principal whose <br/> credential should be acquired.</dd> 
<dt>OM_uint32 time_req</dt> 
<dd>(Integer, read, optional) Number of seconds that <br/> credentials should remain valid. Specify GSS_C_INDEFINITE to <br/> request that the credentials have the maximum permitted lifetime.</dd> 
<dt>const gss_OID_set desired_mechs</dt> 
<dd>(Set of Object IDs, read, optional) Set of <br/> underlying security mechanisms that may be used. <br/> GSS_C_NO_OID_SET may be used to obtain an implementation-specific <br/> default.</dd> 
<dt>gss_cred_usage_t cred_usage</dt> 
<dd>(gss_cred_usage_t, read) GSS_C_BOTH - Credentials may <br/> be used either to initiate or accept security contexts. <br/> GSS_C_INITIATE - Credentials will only be used to initiate <br/> security contexts. GSS_C_ACCEPT - Credentials will only be used <br/> to accept security contexts.</dd> 
<dt>gss_cred_id_t * output_cred_handle</dt> 
<dd>(gss_cred_id_t, modify) The returned <br/> credential handle. Resources associated with this credential <br/> handle must be released by the application after use with a call <br/> to <b>gss_release_cred()</b>.</dd> 
<dt>gss_OID_set * actual_mechs</dt> 
<dd>(Set of Object IDs, modify, optional) The set of <br/> mechanisms for which the credential is valid. Storage associated <br/> with the returned OID-set must be released by the application <br/> after use with a call to <b>gss_release_oid_set()</b>. Specify NULL if <br/> not required.</dd> 
<dt>OM_uint32 * time_rec</dt> 
<dd>(Integer, modify, optional) Actual number of seconds for <br/> which the returned credentials will remain valid. If the <br/> implementation does not support expiration of credentials, the <br/> value GSS_C_INDEFINITE will be returned. Specify NULL if not <br/> required.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Allows an application to acquire a handle for a pre-existing credential by name. GSS-API implementations must impose a local access-control policy on callers of this routine to prevent unauthorized callers from acquiring credentials to which they are not entitled. This routine is not intended to provide a &quot;login to the network&quot; function, as such a function would involve the creation of new credentials rather than merely acquiring a handle to existing credentials. Such functions, if required, should be defined in implementation-specific extensions to the API.</p>
<p>If desired_name is GSS_C_NO_NAME, the call is interpreted as a request for a credential handle that will invoke default behavior when passed to <b>gss_init_sec_context()</b> (if cred_usage is GSS_C_INITIATE or GSS_C_BOTH) or <b>gss_accept_sec_context()</b> (if cred_usage is GSS_C_ACCEPT or GSS_C_BOTH).</p>
<p>Mechanisms should honor the desired_mechs parameter, and return a credential that is suitable to use only with the requested mechanisms. An exception to this is the case where one underlying credential element can be shared by multiple mechanisms; in this case it is permissible for an implementation to indicate all mechanisms with which the credential element may be used. If desired_mechs is an empty set, behavior is undefined.</p>
<p>This routine is expected to be used primarily by context acceptors, since implementations are likely to provide mechanism-specific ways of obtaining GSS-API initiator credentials from the system login process. Some implementations may therefore not support the acquisition of GSS_C_INITIATE or GSS_C_BOTH credentials via gss_acquire_cred for any name other than GSS_C_NO_NAME, or a name produced by applying either gss_inquire_cred to a valid credential, or gss_inquire_context to an active context.</p>
<p>If credential acquisition is time-consuming for a mechanism, the mechanism may choose to delay the actual acquisition until the credential is required (e.g. by gss_init_sec_context or gss_accept_sec_context). Such mechanism-specific implementation decisions should be invisible to the calling application; thus a call of gss_inquire_cred immediately following the call of gss_acquire_cred must return valid credential data, and may therefore incur the overhead of a deferred credential acquisition.</p> <h2>RETURN VALUE</h2>
<p>`GSS_S_COMPLETE`: Successful completion.</p>
<p>`GSS_S_BAD_MECH`: Unavailable mechanism requested.</p>
<p>`GSS_S_BAD_NAMETYPE`: Type contained within desired_name parameter is not supported.</p>
<p>`GSS_S_BAD_NAME`: Value supplied for desired_name parameter is ill formed.</p>
<p>`GSS_S_CREDENTIALS_EXPIRED`: The credentials could not be acquired Because they have expired.</p>
<p>`GSS_S_NO_CRED`: No credentials were found for the specified name.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-gss@gnu.org&gt;. GNU Generic Security Service home page: http://www.gnu.org/software/gss/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gss</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>gss</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gss</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
