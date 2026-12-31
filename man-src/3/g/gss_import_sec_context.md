---

title: "gss_import_sec_context(3)"
name: "gss_import_sec_context"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gss_import_sec_context/"
description: "gss_import_sec_context – API function"
---

<p>gss_import_sec_context – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gss.h&gt;
OM_uint32 gss_import_sec_context(OM_uint32 * minor_status, const gss_buffer_t interprocess_token, gss_ctx_id_t * context_handle);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>OM_uint32 * minor_status</dt> 
<dd>(Integer, modify) Mechanism specific status code.</dd> 
<dt>const gss_buffer_t interprocess_token</dt> 
<dd>(buffer, opaque, modify) Token received from <br/> exporting process</dd> 
<dt>gss_ctx_id_t * context_handle</dt> 
<dd>(gss_ctx_id_t, modify) Context handle of newly <br/> reactivated context. Resources associated with this context <br/> handle must be released by the application after use with a call <br/> to <b>gss_delete_sec_context()</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Allows a process to import a security context established by another process. A given interprocess token may be imported only once. See gss_export_sec_context.</p> <h2>RETURN VALUE</h2>
<p>`GSS_S_COMPLETE`: Successful completion.</p>
<p>`GSS_S_NO_CONTEXT`: The token did not contain a valid context reference.</p>
<p>`GSS_S_DEFECTIVE_TOKEN`: The token was invalid.</p>
<p>`GSS_S_UNAVAILABLE`: The operation is unavailable.</p>
<p>`GSS_S_UNAUTHORIZED`: Local policy prevents the import of this <br/> context by the current process.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-gss@gnu.org&gt;. GNU Generic Security Service home page: http://www.gnu.org/software/gss/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gss</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>gss</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gss</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
