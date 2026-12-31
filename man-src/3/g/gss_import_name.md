---

title: "gss_import_name(3)"
name: "gss_import_name"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gss_import_name/"
description: "gss_import_name – API function"
---

<p>gss_import_name – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gss.h&gt;
OM_uint32 gss_import_name(OM_uint32 * minor_status, const gss_buffer_t input_name_buffer, const gss_OID input_name_type, gss_name_t * output_name);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>OM_uint32 * minor_status</dt> 
<dd>(Integer, modify) Mechanism specific status code.</dd> 
<dt>const gss_buffer_t input_name_buffer</dt> 
<dd>(buffer, octet-string, read) Buffer containing <br/> contiguous string name to convert.</dd> 
<dt>const gss_OID input_name_type</dt> 
<dd>(Object ID, read, optional) Object ID specifying <br/> type of printable name. Applications may specify either <br/> GSS_C_NO_OID to use a mechanism-specific default printable <br/> syntax, or an OID recognized by the GSS-API implementation to <br/> name a specific namespace.</dd> 
<dt>gss_name_t * output_name</dt> 
<dd>(gss_name_t, modify) Returned name in internal form. <br/> Storage associated with this name must be freed by the <br/> application after use with a call to <b>gss_release_name()</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Convert a contiguous string name to internal form. In general, the internal name returned (via the <i>output_name</i> parameter) will not be an MN; the exception to this is if the <i>input_name_type</i> indicates that the contiguous string provided via the <i>input_name_buffer</i> parameter is of type GSS_C_NT_EXPORT_NAME, in which case the returned internal name will be an MN for the mechanism that exported the name.</p> <h2>RETURN VALUE</h2>
<p>`GSS_S_COMPLETE`: Successful completion.</p>
<p>`GSS_S_BAD_NAMETYPE`: The input_name_type was unrecognized.</p>
<p>`GSS_S_BAD_NAME`: The input_name parameter could not be interpreted as a name of the specified type.</p>
<p>`GSS_S_BAD_MECH`: The input name-type was GSS_C_NT_EXPORT_NAME, but the mechanism contained within the input-name is not supported.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-gss@gnu.org&gt;. GNU Generic Security Service home page: http://www.gnu.org/software/gss/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gss</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>gss</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gss</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
