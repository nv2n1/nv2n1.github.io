---

title: "gss_inquire_cred_by_mech(3)"
name: "gss_inquire_cred_by_mech"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gss_inquire_cred_by_mech/"
description: "gss_inquire_cred_by_mech – API function"
---

<p>gss_inquire_cred_by_mech – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gss.h&gt;
OM_uint32 gss_inquire_cred_by_mech(OM_uint32 * minor_status, const gss_cred_id_t cred_handle, const gss_OID mech_type, gss_name_t * name, OM_uint32 * initiator_lifetime, OM_uint32 * acceptor_lifetime, gss_cred_usage_t * cred_usage);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>OM_uint32 * minor_status</dt> 
<dd>(Integer, modify) Mechanism specific status code.</dd> 
<dt>const gss_cred_id_t cred_handle</dt> 
<dd>(gss_cred_id_t, read) A handle that refers to the <br/> target credential. Specify GSS_C_NO_CREDENTIAL to inquire about <br/> the default initiator principal.</dd> 
<dt>const gss_OID mech_type</dt> 
<dd>(gss_OID, read) The mechanism for which information <br/> should be returned.</dd> 
<dt>gss_name_t * name</dt> 
<dd>(gss_name_t, modify, optional) The name whose identity the <br/> credential asserts. Storage associated with this name must be <br/> freed by the application after use with a call to <br/> <b>gss_release_name()</b>. Specify NULL if not required.</dd> 
<dt>OM_uint32 * initiator_lifetime</dt> 
<dd>(Integer, modify, optional) The number of <br/> seconds for which the credential will remain capable of <br/> initiating security contexts under the specified mechanism. If <br/> the credential can no longer be used to initiate contexts, or if <br/> the credential usage for this mechanism is GSS_C_ACCEPT, this <br/> parameter will be set to zero. If the implementation does not <br/> support expiration of initiator credentials, the value <br/> GSS_C_INDEFINITE will be returned. Specify NULL if not required.</dd> 
<dt>OM_uint32 * acceptor_lifetime</dt> 
<dd>(Integer, modify, optional) The number of <br/> seconds for which the credential will remain capable of accepting <br/> security contexts under the specified mechanism. If the <br/> credential can no longer be used to accept contexts, or if the <br/> credential usage for this mechanism is GSS_C_INITIATE, this <br/> parameter will be set to zero. If the implementation does not <br/> support expiration of acceptor credentials, the value <br/> GSS_C_INDEFINITE will be returned. Specify NULL if not required.</dd> 
<dt>gss_cred_usage_t * cred_usage</dt> 
<dd>(gss_cred_usage_t, modify, optional) How the <br/> credential may be used with the specified mechanism. One of the <br/> following: GSS_C_INITIATE, GSS_C_ACCEPT, GSS_C_BOTH. Specify NULL <br/> if not required.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Obtains per-mechanism information about a credential.</p> <h2>RETURN VALUE</h2>
<p>`GSS_S_COMPLETE`: Successful completion.</p>
<p>`GSS_S_NO_CRED`: The referenced credentials could not be accessed.</p>
<p>`GSS_S_DEFECTIVE_CREDENTIAL`: The referenced credentials were invalid.</p>
<p>`GSS_S_CREDENTIALS_EXPIRED`: The referenced credentials have expired. If the lifetime parameter was not passed as NULL, it will be set to 0.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-gss@gnu.org&gt;. GNU Generic Security Service home page: http://www.gnu.org/software/gss/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gss</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>gss</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gss</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
