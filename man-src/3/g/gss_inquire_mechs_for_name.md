---

title: "gss_inquire_mechs_for_name(3)"
name: "gss_inquire_mechs_for_name"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gss_inquire_mechs_for_name/"
description: "gss_inquire_mechs_for_name – API function"
---

<p>gss_inquire_mechs_for_name – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gss.h&gt;
OM_uint32 gss_inquire_mechs_for_name(OM_uint32 * minor_status, const gss_name_t input_name, gss_OID_set * mech_types);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>OM_uint32 * minor_status</dt> 
<dd>(Integer, modify) Mechanism specific status code.</dd> 
<dt>const gss_name_t input_name</dt> 
<dd>(gss_name_t, read) The name to which the inquiry <br/> relates.</dd> 
<dt>gss_OID_set * mech_types</dt> 
<dd>(gss_OID_set, modify) Set of mechanisms that may <br/> support the specified name. The returned OID set must be freed <br/> by the caller after use with a call to <b>gss_release_oid_set()</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Returns the set of mechanisms supported by the GSS-API implementation that may be able to process the specified name.</p>
<p>Each mechanism returned will recognize at least one element within the name. It is permissible for this routine to be implemented within a mechanism-independent GSS-API layer, using the type information contained within the presented name, and based on registration information provided by individual mechanism implementations. This means that the returned mech_types set may indicate that a particular mechanism will understand the name when in fact it would refuse to accept the name as input to gss_canonicalize_name, gss_init_sec_context, gss_acquire_cred or gss_add_cred (due to some property of the specific name, as opposed to the name type). Thus this routine should be used only as a prefilter for a call to a subsequent mechanism-specific routine.</p> <h2>RETURN VALUE</h2>
<p>`GSS_S_COMPLETE`: Successful completion.</p>
<p>`GSS_S_BAD_NAME`: The input_name parameter was ill-formed.</p>
<p>`GSS_S_BAD_NAMETYPE`: The input_name parameter contained an invalid or unsupported type of name.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-gss@gnu.org&gt;. GNU Generic Security Service home page: http://www.gnu.org/software/gss/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gss</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>gss</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gss</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
