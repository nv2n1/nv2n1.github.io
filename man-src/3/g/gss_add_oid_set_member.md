---

title: "gss_add_oid_set_member(3)"
name: "gss_add_oid_set_member"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gss_add_oid_set_member/"
description: "gss_add_oid_set_member – API function"
---

<p>gss_add_oid_set_member – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gss.h&gt;
OM_uint32 gss_add_oid_set_member(OM_uint32 * minor_status, const gss_OID member_oid, gss_OID_set * oid_set);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>OM_uint32 * minor_status</dt> 
<dd>(integer, modify) Mechanism specific status code.</dd> 
<dt>const gss_OID member_oid</dt> 
<dd>(Object ID, read) The object identifier to copied into <br/> the set.</dd> 
<dt>gss_OID_set * oid_set</dt> 
<dd>(Set of Object ID, modify) The set in which the object <br/> identifier should be inserted.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Add an Object Identifier to an Object Identifier set. This routine is intended for use in conjunction with gss_create_empty_oid_set when constructing a set of mechanism OIDs for input to gss_acquire_cred. The oid_set parameter must refer to an OID-set that was created by GSS-API (e.g. a set returned by <b>gss_create_empty_oid_set()</b>). GSS-API creates a copy of the member_oid and inserts this copy into the set, expanding the storage allocated to the OID-set's elements array if necessary. The routine may add the new member OID anywhere within the elements array, and implementations should verify that the new member_oid is not already contained within the elements array; if the member_oid is already present, the oid_set should remain unchanged.</p> <h2>RETURN VALUE</h2>
<p>`GSS_S_COMPLETE`: Successful completion.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-gss@gnu.org&gt;. GNU Generic Security Service home page: http://www.gnu.org/software/gss/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gss</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>gss</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gss</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
