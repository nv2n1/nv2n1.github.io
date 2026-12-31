---

title: "gss_test_oid_set_member(3)"
name: "gss_test_oid_set_member"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gss_test_oid_set_member/"
description: "gss_test_oid_set_member – API function"
---

<p>gss_test_oid_set_member – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gss.h&gt;
OM_uint32 gss_test_oid_set_member(OM_uint32 * minor_status, const gss_OID member, const gss_OID_set set, int * present);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>OM_uint32 * minor_status</dt> 
<dd>(integer, modify) Mechanism specific status code.</dd> 
<dt>const gss_OID member</dt> 
<dd>(Object ID, read) The object identifier whose presence is <br/> to be tested.</dd> 
<dt>const gss_OID_set set</dt> 
<dd>(Set of Object ID, read) The Object Identifier set.</dd> 
<dt>int * present</dt> 
<dd>(Boolean, modify) Non-zero if the specified OID is a <br/> member of the set, zero if not.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Interrogate an Object Identifier set to determine whether a specified Object Identifier is a member. This routine is intended to be used with OID sets returned by <b>gss_indicate_mechs()</b>, <b>gss_acquire_cred()</b>, and <b>gss_inquire_cred()</b>, but will also work with user-generated sets.</p> <h2>RETURN VALUE</h2>
<p>`GSS_S_COMPLETE`: Successful completion.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-gss@gnu.org&gt;. GNU Generic Security Service home page: http://www.gnu.org/software/gss/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gss</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>gss</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gss</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
