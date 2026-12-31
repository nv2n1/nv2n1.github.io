---

title: "gss_inquire_names_for_mech(3)"
name: "gss_inquire_names_for_mech"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gss_inquire_names_for_mech/"
description: "gss_inquire_names_for_mech – API function"
---

<p>gss_inquire_names_for_mech – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gss.h&gt;
OM_uint32 gss_inquire_names_for_mech(OM_uint32 * minor_status, const gss_OID mechanism, gss_OID_set * name_types);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>OM_uint32 * minor_status</dt> 
<dd>(Integer, modify) Mechanism specific status code.</dd> 
<dt>const gss_OID mechanism</dt> 
<dd>(gss_OID, read) The mechanism to be interrogated.</dd> 
<dt>gss_OID_set * name_types</dt> 
<dd>(gss_OID_set, modify) Set of name-types supported by <br/> the specified mechanism. The returned OID set must be freed by <br/> the application after use with a call to <b>gss_release_oid_set()</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Returns the set of nametypes supported by the specified mechanism.</p> <h2>RETURN VALUE</h2>
<p>`GSS_S_COMPLETE`: Successful completion.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-gss@gnu.org&gt;. GNU Generic Security Service home page: http://www.gnu.org/software/gss/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gss</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>gss</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gss</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
