---

title: "gss_duplicate_name(3)"
name: "gss_duplicate_name"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gss_duplicate_name/"
description: "gss_duplicate_name – API function"
---

<p>gss_duplicate_name – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gss.h&gt;
OM_uint32 gss_duplicate_name(OM_uint32 * minor_status, const gss_name_t src_name, gss_name_t * dest_name);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>OM_uint32 * minor_status</dt> 
<dd>(Integer, modify) Mechanism specific status code.</dd> 
<dt>const gss_name_t src_name</dt> 
<dd>(gss_name_t, read) Internal name to be duplicated.</dd> 
<dt>gss_name_t * dest_name</dt> 
<dd>(gss_name_t, modify) The resultant copy of <i>src_name</i>. <br/> Storage associated with this name must be freed by the application <br/> after use with a call to <b>gss_release_name()</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Create an exact duplicate of the existing internal name <i>src_name</i>. The new <i>dest_name</i> will be independent of src_name (i.e. <i>src_name</i> and <i>dest_name</i> must both be released, and the release of one shall not affect the validity of the other).</p> <h2>RETURN VALUE</h2>
<p>`GSS_S_COMPLETE`: Successful completion.</p>
<p>`GSS_S_BAD_NAME`: The src_name parameter was ill-formed.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-gss@gnu.org&gt;. GNU Generic Security Service home page: http://www.gnu.org/software/gss/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gss</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>gss</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gss</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
