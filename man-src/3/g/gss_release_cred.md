---

title: "gss_release_cred(3)"
name: "gss_release_cred"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gss_release_cred/"
description: "gss_release_cred – API function"
---

<p>gss_release_cred – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gss.h&gt;
OM_uint32 gss_release_cred(OM_uint32 * minor_status, gss_cred_id_t * cred_handle);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>OM_uint32 * minor_status</dt> 
<dd>(Integer, modify) Mechanism specific status code.</dd> 
<dt>gss_cred_id_t * cred_handle</dt> 
<dd>(gss_cred_id_t, modify, optional) Opaque handle <br/> identifying credential to be released. If GSS_C_NO_CREDENTIAL is <br/> supplied, the routine will complete successfully, but will do <br/> nothing.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Informs GSS-API that the specified credential handle is no longer required by the application, and frees associated resources. The cred_handle is set to GSS_C_NO_CREDENTIAL on successful completion of this call.</p> <h2>RETURN VALUE</h2>
<p>`GSS_S_COMPLETE`: Successful completion.</p>
<p>`GSS_S_NO_CRED`: Credentials could not be accessed.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-gss@gnu.org&gt;. GNU Generic Security Service home page: http://www.gnu.org/software/gss/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gss</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>gss</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gss</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
