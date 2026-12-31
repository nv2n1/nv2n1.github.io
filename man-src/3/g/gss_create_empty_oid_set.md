---

title: "gss_create_empty_oid_set(3)"
name: "gss_create_empty_oid_set"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gss_create_empty_oid_set/"
description: "gss_create_empty_oid_set – API function"
---

<p>gss_create_empty_oid_set – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gss.h&gt;
OM_uint32 gss_create_empty_oid_set(OM_uint32 * minor_status, gss_OID_set * oid_set);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>OM_uint32 * minor_status</dt> 
<dd>(integer, modify) Mechanism specific status code.</dd> 
<dt>gss_OID_set * oid_set</dt> 
<dd>(Set of Object IDs, modify) The empty object identifier <br/> set. The routine will allocate the gss_OID_set_desc object, <br/> which the application must free after use with a call to <br/> <b>gss_release_oid_set()</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Create an object-identifier set containing no object identifiers, to which members may be subsequently added using the <b>gss_add_oid_set_member()</b> routine. These routines are intended to be used to construct sets of mechanism object identifiers, for input to gss_acquire_cred.</p> <h2>RETURN VALUE</h2>
<p>`GSS_S_COMPLETE`: Successful completion.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-gss@gnu.org&gt;. GNU Generic Security Service home page: http://www.gnu.org/software/gss/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gss</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>gss</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gss</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
