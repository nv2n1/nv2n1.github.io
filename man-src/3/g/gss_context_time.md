---

title: "gss_context_time(3)"
name: "gss_context_time"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gss_context_time/"
description: "gss_context_time – API function"
---

<p>gss_context_time – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gss.h&gt;
OM_uint32 gss_context_time(OM_uint32 * minor_status, const gss_ctx_id_t context_handle, OM_uint32 * time_rec);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>OM_uint32 * minor_status</dt> 
<dd>(Integer, modify) Implementation specific status <br/> code.</dd> 
<dt>const gss_ctx_id_t context_handle</dt> 
<dd>(gss_ctx_id_t, read) Identifies the context to be <br/> interrogated.</dd> 
<dt>OM_uint32 * time_rec</dt> 
<dd>(Integer, modify) Number of seconds that the context <br/> will remain valid. If the context has already expired, zero will <br/> be returned.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Determines the number of seconds for which the specified context will remain valid.</p> <h2>RETURN VALUE</h2>
<p>`GSS_S_COMPLETE`: Successful completion.</p>
<p>`GSS_S_CONTEXT_EXPIRED`: The context has already expired.</p>
<p>`GSS_S_NO_CONTEXT`: The context_handle parameter did not identify a valid context</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-gss@gnu.org&gt;. GNU Generic Security Service home page: http://www.gnu.org/software/gss/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gss</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>gss</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gss</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
