---

title: "gss_wrap_size_limit(3)"
name: "gss_wrap_size_limit"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gss_wrap_size_limit/"
description: "gss_wrap_size_limit – API function"
---

<p>gss_wrap_size_limit – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gss.h&gt;
OM_uint32 gss_wrap_size_limit(OM_uint32 * minor_status, const gss_ctx_id_t context_handle, int conf_req_flag, gss_qop_t qop_req, OM_uint32 req_output_size, OM_uint32 * max_input_size);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>OM_uint32 * minor_status</dt> 
<dd>(Integer, modify) Mechanism specific status code.</dd> 
<dt>const gss_ctx_id_t context_handle</dt> 
<dd>(gss_ctx_id_t, read) A handle that refers to the <br/> security over which the messages will be sent.</dd> 
<dt>int conf_req_flag</dt> 
<dd>(Boolean, read) Indicates whether gss_wrap will be <br/> asked to apply confidentiality protection in addition to <br/> integrity protection. See the routine description for gss_wrap <br/> for more details.</dd> 
<dt>gss_qop_t qop_req</dt> 
<dd>(gss_qop_t, read) Indicates the level of protection that <br/> gss_wrap will be asked to provide. See the routine description <br/> for gss_wrap for more details.</dd> 
<dt>OM_uint32 req_output_size</dt> 
<dd>(Integer, read) The desired maximum size for <br/> tokens emitted by gss_wrap.</dd> 
<dt>OM_uint32 * max_input_size</dt> 
<dd>(Integer, modify) The maximum input message size <br/> that may be presented to gss_wrap in order to guarantee that the <br/> emitted token shall be no larger than req_output_size bytes.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Allows an application to determine the maximum message size that, if presented to gss_wrap with the same conf_req_flag and qop_req parameters, will result in an output token containing no more than req_output_size bytes.</p>
<p>This call is intended for use by applications that communicate over protocols that impose a maximum message size. It enables the application to fragment messages prior to applying protection.</p>
<p>GSS-API implementations are recommended but not required to detect invalid QOP values when <b>gss_wrap_size_limit()</b> is called. This routine guarantees only a maximum message size, not the availability of specific QOP values for message protection.</p>
<p>Successful completion of this call does not guarantee that gss_wrap will be able to protect a message of length max_input_size bytes, since this ability may depend on the availability of system resources at the time that gss_wrap is called. However, if the implementation itself imposes an upper limit on the length of messages that may be processed by gss_wrap, the implementation should not return a value via max_input_bytes that is greater than this length.</p> <h2>RETURN VALUE</h2>
<p>`GSS_S_COMPLETE`: Successful completion.</p>
<p>`GSS_S_NO_CONTEXT`: The referenced context could not be accessed.</p>
<p>`GSS_S_CONTEXT_EXPIRED`: The context has expired.</p>
<p>`GSS_S_BAD_QOP`: The specified QOP is not supported by the mechanism.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-gss@gnu.org&gt;. GNU Generic Security Service home page: http://www.gnu.org/software/gss/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gss</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>gss</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gss</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
