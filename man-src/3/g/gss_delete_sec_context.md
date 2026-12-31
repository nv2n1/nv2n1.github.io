---

title: "gss_delete_sec_context(3)"
name: "gss_delete_sec_context"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gss_delete_sec_context/"
description: "gss_delete_sec_context – API function"
---

<p>gss_delete_sec_context – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gss.h&gt;
OM_uint32 gss_delete_sec_context(OM_uint32 * minor_status, gss_ctx_id_t * context_handle, gss_buffer_t output_token);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>OM_uint32 * minor_status</dt> 
<dd>(Integer, modify) Mechanism specific status code.</dd> 
<dt>gss_ctx_id_t * context_handle</dt> 
<dd>(gss_ctx_id_t, modify) Context handle identifying <br/> context to delete. After deleting the context, the GSS-API will <br/> set this context handle to GSS_C_NO_CONTEXT.</dd> 
<dt>gss_buffer_t output_token</dt> 
<dd>(buffer, opaque, modify, optional) Token to be sent <br/> to remote application to instruct it to also delete the context. <br/> It is recommended that applications specify GSS_C_NO_BUFFER for <br/> this parameter, requesting local deletion only. If a buffer <br/> parameter is provided by the application, the mechanism may <br/> return a token in it; mechanisms that implement only local <br/> deletion should set the length field of this token to zero to <br/> indicate to the application that no token is to be sent to the <br/> peer.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Delete a security context. gss_delete_sec_context will delete the local data structures associated with the specified security context, and may generate an output_token, which when passed to the peer gss_process_context_token will instruct it to do likewise. If no token is required by the mechanism, the GSS-API should set the length field of the output_token (if provided) to zero. No further security services may be obtained using the context specified by context_handle.</p>
<p>In addition to deleting established security contexts, gss_delete_sec_context must also be able to delete &quot;half-built&quot; security contexts resulting from an incomplete sequence of <b>gss_init_sec_context()</b>/<b>gss_accept_sec_context()</b> calls.</p>
<p>The output_token parameter is retained for compatibility with version 1 of the GSS-API. It is recommended that both peer applications invoke gss_delete_sec_context passing the value GSS_C_NO_BUFFER for the output_token parameter, indicating that no token is required, and that gss_delete_sec_context should simply delete local context data structures. If the application does pass a valid buffer to gss_delete_sec_context, mechanisms are encouraged to return a zero-length token, indicating that no peer action is necessary, and that no token should be transferred by the application.</p> <h2>RETURN VALUE</h2>
<p>`GSS_S_COMPLETE`: Successful completion.</p>
<p>`GSS_S_NO_CONTEXT`: No valid context was supplied.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-gss@gnu.org&gt;. GNU Generic Security Service home page: http://www.gnu.org/software/gss/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gss</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>gss</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gss</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
