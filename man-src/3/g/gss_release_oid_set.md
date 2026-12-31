---

title: "gss_release_oid_set(3)"
name: "gss_release_oid_set"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gss_release_oid_set/"
description: "gss_release_oid_set – API function"
---

<p>gss_release_oid_set – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gss.h&gt;
OM_uint32 gss_release_oid_set(OM_uint32 * minor_status, gss_OID_set * set);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>OM_uint32 * minor_status</dt> 
<dd>(integer, modify) Mechanism specific status code.</dd> 
<dt>gss_OID_set * set</dt> 
<dd>(Set of Object IDs, modify) The storage associated with the <br/> gss_OID_set will be deleted.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Free storage associated with a GSSAPI-generated gss_OID_set object. The set parameter must refer to an OID-set that was returned from a GSS-API routine. <b>gss_release_oid_set()</b> will free the storage associated with each individual member OID, the OID set's elements array, and the gss_OID_set_desc.</p>
<p>The gss_OID_set parameter is set to GSS_C_NO_OID_SET on successful completion of this routine.</p> <h2>RETURN VALUE</h2>
<p>`GSS_S_COMPLETE`: Successful completion.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-gss@gnu.org&gt;. GNU Generic Security Service home page: http://www.gnu.org/software/gss/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gss</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>gss</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gss</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
