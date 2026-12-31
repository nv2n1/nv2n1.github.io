---

title: "gss_release_buffer(3)"
name: "gss_release_buffer"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gss_release_buffer/"
description: "gss_release_buffer – API function"
---

<p>gss_release_buffer – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gss.h&gt;
OM_uint32 gss_release_buffer(OM_uint32 * minor_status, gss_buffer_t buffer);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>OM_uint32 * minor_status</dt> 
<dd>(integer, modify) Mechanism specific status code.</dd> 
<dt>gss_buffer_t buffer</dt> 
<dd>(buffer, modify) The storage associated with the buffer <br/> will be deleted. The gss_buffer_desc object will not be freed, <br/> but its length field will be zeroed.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Free storage associated with a buffer. The storage must have been allocated by a GSS-API routine. In addition to freeing the associated storage, the routine will zero the length field in the descriptor to which the buffer parameter refers, and implementations are encouraged to additionally set the pointer field in the descriptor to NULL. Any buffer object returned by a GSS-API routine may be passed to gss_release_buffer (even if there is no storage associated with the buffer).</p> <h2>RETURN VALUE</h2>
<p>`GSS_S_COMPLETE`: Successful completion.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-gss@gnu.org&gt;. GNU Generic Security Service home page: http://www.gnu.org/software/gss/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gss</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>gss</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gss</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
