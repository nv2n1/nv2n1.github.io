---

title: "gss_indicate_mechs(3)"
name: "gss_indicate_mechs"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gss_indicate_mechs/"
description: "gss_indicate_mechs – API function"
---

<p>gss_indicate_mechs – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gss.h&gt;
OM_uint32 gss_indicate_mechs(OM_uint32 * minor_status, gss_OID_set * mech_set);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>OM_uint32 * minor_status</dt> 
<dd>(integer, modify) Mechanism specific status code.</dd> 
<dt>gss_OID_set * mech_set</dt> 
<dd>(set of Object IDs, modify) Set of <br/> implementation-supported mechanisms. The returned gss_OID_set <br/> value will be a dynamically-allocated OID set, that should be <br/> released by the caller after use with a call to <br/> <b>gss_release_oid_set()</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Allows an application to determine which underlying security mechanisms are available.</p> <h2>RETURN VALUE</h2>
<p>`GSS_S_COMPLETE`: Successful completion.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-gss@gnu.org&gt;. GNU Generic Security Service home page: http://www.gnu.org/software/gss/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gss</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>gss</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gss</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
