---

title: "gss_compare_name(3)"
name: "gss_compare_name"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gss_compare_name/"
description: "gss_compare_name – API function"
---

<p>gss_compare_name – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gss.h&gt;
OM_uint32 gss_compare_name(OM_uint32 * minor_status, const gss_name_t name1, const gss_name_t name2, int * name_equal);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>OM_uint32 * minor_status</dt> 
<dd>(Integer, modify) Mechanism specific status code.</dd> 
<dt>const gss_name_t name1</dt> 
<dd>(gss_name_t, read) Internal-form name.</dd> 
<dt>const gss_name_t name2</dt> 
<dd>(gss_name_t, read) Internal-form name.</dd> 
<dt>int * name_equal</dt> 
<dd>(boolean, modify) Non-zero - names refer to same <br/> entity. Zero - names refer to different entities (strictly, the <br/> names are not known to refer to the same identity).</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Allows an application to compare two internal-form names to determine whether they refer to the same entity.</p>
<p>If either name presented to gss_compare_name denotes an anonymous principal, the routines should indicate that the two names do not refer to the same identity.</p> <h2>RETURN VALUE</h2>
<p>`GSS_S_COMPLETE`: Successful completion.</p>
<p>`GSS_S_BAD_NAMETYPE`: The two names were of incomparable types.</p>
<p>`GSS_S_BAD_NAME`: One or both of name1 or name2 was ill-formed.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-gss@gnu.org&gt;. GNU Generic Security Service home page: http://www.gnu.org/software/gss/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gss</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>gss</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gss</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
