---

title: "gss_display_status(3)"
name: "gss_display_status"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gss_display_status/"
description: "gss_display_status – API function"
---

<p>gss_display_status – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gss.h&gt;
OM_uint32 gss_display_status(OM_uint32 * minor_status, OM_uint32 status_value, int status_type, const gss_OID mech_type, OM_uint32 * message_context, gss_buffer_t status_string);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>OM_uint32 * minor_status</dt> 
<dd>(integer, modify) Mechanism specific status code.</dd> 
<dt>OM_uint32 status_value</dt> 
<dd>(Integer, read) Status value to be converted.</dd> 
<dt>int status_type</dt> 
<dd>(Integer, read) GSS_C_GSS_CODE - status_value is a <br/> GSS status code. GSS_C_MECH_CODE - status_value is a mechanism <br/> status code.</dd> 
<dt>const gss_OID mech_type</dt> 
<dd>(Object ID, read, optional) Underlying mechanism (used <br/> to interpret a minor status value). Supply GSS_C_NO_OID to obtain <br/> the system default.</dd> 
<dt>OM_uint32 * message_context</dt> 
<dd>(Integer, read/modify) Should be initialized to <br/> zero by the application prior to the first call. On return from <br/> <b>gss_display_status()</b>, a non-zero status_value parameter indicates <br/> that additional messages may be extracted from the status code <br/> via subsequent calls to <b>gss_display_status()</b>, passing the same <br/> status_value, status_type, mech_type, and message_context <br/> parameters.</dd> 
<dt>gss_buffer_t status_string</dt> 
<dd>(buffer, character string, modify) Textual <br/> interpretation of the status_value. Storage associated with this <br/> parameter must be freed by the application after use with a call <br/> to <b>gss_release_buffer()</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Allows an application to obtain a textual representation of a GSS-API status code, for display to the user or for logging purposes. Since some status values may indicate multiple conditions, applications may need to call gss_display_status multiple times, each call generating a single text string. The message_context parameter is used by gss_display_status to store state information about which error messages have already been extracted from a given status_value; message_context must be initialized to 0 by the application prior to the first call, and gss_display_status will return a non-zero value in this parameter if there are further messages to extract.</p>
<p>The message_context parameter contains all state information required by gss_display_status in order to extract further messages from the status_value; even when a non-zero value is returned in this parameter, the application is not required to call gss_display_status again unless subsequent messages are desired. The following code extracts all messages from a given status code and prints them to stderr:</p>

<p>--------------------------------------------------- OM_uint32 message_context; OM_uint32 status_code; OM_uint32 maj_status; OM_uint32 min_status; gss_buffer_desc status_string;</p>
<p> <br/> ...</p>
<p>message_context = 0;</p>
<p>do { <br/> maj_status = gss_display_status ( <br/> &amp;min_status, <br/> status_code, <br/> GSS_C_GSS_CODE, <br/> GSS_C_NO_OID, <br/> &amp;message_context, <br/> &amp;status_string)</p>
<p> <br/> fprintf(stderr, <br/> &quot;%.*s0, <br/> (int)status_string.length,</p>
<p> <br/> (char *)status_string.value);</p>
<p> <br/> gss_release_buffer(&amp;min_status, &amp;status_string);</p>
<p>} while (message_context != 0); ---------------------------------------------------</p> <h2>RETURN VALUE</h2>
<p>`GSS_S_COMPLETE`: Successful completion.</p>
<p>`GSS_S_BAD_MECH`: Indicates that translation in accordance with an unsupported mechanism type was requested.</p>
<p>`GSS_S_BAD_STATUS`: The status value was not recognized, or the status type was neither GSS_C_GSS_CODE nor GSS_C_MECH_CODE.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-gss@gnu.org&gt;. GNU Generic Security Service home page: http://www.gnu.org/software/gss/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gss</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>gss</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gss</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
