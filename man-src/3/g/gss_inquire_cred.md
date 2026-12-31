---

title: "gss_inquire_cred(3)"
name: "gss_inquire_cred"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gss_inquire_cred/"
description: "gss_inquire_cred – API function"
---

<p>gss_inquire_cred – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gss.h&gt;
OM_uint32 gss_inquire_cred(OM_uint32 * minor_status, const gss_cred_id_t cred_handle, gss_name_t * name, OM_uint32 * lifetime, gss_cred_usage_t * cred_usage, gss_OID_set * mechanisms);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>OM_uint32 * minor_status</dt> 
<dd>(integer, modify) Mechanism specific status code.</dd> 
<dt>const gss_cred_id_t cred_handle</dt> 
<dd>(gss_cred_id_t, read) A handle that refers to the <br/> target credential. Specify GSS_C_NO_CREDENTIAL to inquire about <br/> the default initiator principal.</dd> 
<dt>gss_name_t * name</dt> 
<dd>(gss_name_t, modify, optional) The name whose identity the <br/> credential asserts. Storage associated with this name should be <br/> freed by the application after use with a call to <br/> <b>gss_release_name()</b>. Specify NULL if not required.</dd> 
<dt>OM_uint32 * lifetime</dt> 
<dd>(Integer, modify, optional) The number of seconds for <br/> which the credential will remain valid. If the credential has <br/> expired, this parameter will be set to zero. If the <br/> implementation does not support credential expiration, the value <br/> GSS_C_INDEFINITE will be returned. Specify NULL if not required.</dd> 
<dt>gss_cred_usage_t * cred_usage</dt> 
<dd>(gss_cred_usage_t, modify, optional) How the <br/> credential may be used. One of the following: GSS_C_INITIATE, <br/> GSS_C_ACCEPT, GSS_C_BOTH. Specify NULL if not required.</dd> 
<dt>gss_OID_set * mechanisms</dt> 
<dd>(gss_OID_set, modify, optional) Set of mechanisms <br/> supported by the credential. Storage associated with this OID <br/> set must be freed by the application after use with a call to <br/> <b>gss_release_oid_set()</b>. Specify NULL if not required.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Obtains information about a credential.</p> <h2>RETURN VALUE</h2>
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
