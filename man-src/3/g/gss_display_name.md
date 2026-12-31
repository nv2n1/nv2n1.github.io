---

title: "gss_display_name(3)"
name: "gss_display_name"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gss_display_name/"
description: "gss_display_name – API function"
---

<p>gss_display_name – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gss.h&gt;
OM_uint32 gss_display_name(OM_uint32 * minor_status, const gss_name_t input_name, gss_buffer_t output_name_buffer, gss_OID * output_name_type);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>OM_uint32 * minor_status</dt> 
<dd>(Integer, modify) Mechanism specific status code.</dd> 
<dt>const gss_name_t input_name</dt> 
<dd>(gss_name_t, read) Name to be displayed.</dd> 
<dt>gss_buffer_t output_name_buffer</dt> 
<dd>(buffer, character-string, modify) Buffer to <br/> receive textual name string. The application must free storage <br/> associated with this name after use with a call to <br/> <b>gss_release_buffer()</b>.</dd> 
<dt>gss_OID * output_name_type</dt> 
<dd>(Object ID, modify, optional) The type of the <br/> returned name. The returned gss_OID will be a pointer into <br/> static storage, and should be treated as read-only by the caller <br/> (in particular, the application should not attempt to free <br/> it). Specify NULL if not required.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Allows an application to obtain a textual representation of an opaque internal-form name for display purposes. The syntax of a printable name is defined by the GSS-API implementation.</p>
<p>If input_name denotes an anonymous principal, the implementation should return the gss_OID value GSS_C_NT_ANONYMOUS as the output_name_type, and a textual name that is syntactically distinct from all valid supported printable names in output_name_buffer.</p>
<p>If input_name was created by a call to gss_import_name, specifying GSS_C_NO_OID as the name-type, implementations that employ lazy conversion between name types may return GSS_C_NO_OID via the output_name_type parameter.</p> <h2>RETURN VALUE</h2>
<p>`GSS_S_COMPLETE`: Successful completion.</p>
<p>`GSS_S_BAD_NAME`: <i>input_name</i> was ill-formed.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-gss@gnu.org&gt;. GNU Generic Security Service home page: http://www.gnu.org/software/gss/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gss</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>gss</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gss</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
