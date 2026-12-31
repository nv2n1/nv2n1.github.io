---

title: "gss_oid_equal(3)"
name: "gss_oid_equal"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gss_oid_equal/"
description: "gss_oid_equal – API function"
---

<p>gss_oid_equal – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gss.h&gt;
int gss_oid_equal(gss_const_OID first_oid, gss_const_OID second_oid);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gss_const_OID first_oid</dt> 
<dd>(Object ID, read) First Object identifier.</dd> 
<dt>gss_const_OID second_oid</dt> 
<dd>(Object ID, read) First Object identifier.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Compare two OIDs for equality. The comparison is &quot;deep&quot;, i.e., the actual byte sequences of the OIDs are compared instead of just the pointer equality. This function is standardized in RFC 6339.</p> <h2>RETURN VALUE</h2>
<p>Returns boolean value true when the two OIDs are <br/> equal, otherwise false.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-gss@gnu.org&gt;. GNU Generic Security Service home page: http://www.gnu.org/software/gss/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gss</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>gss</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gss</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
