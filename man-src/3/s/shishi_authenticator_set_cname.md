---
title: "shishi_authenticator_set_cname(3)"
name: "shishi_authenticator_set_cname"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_authenticator_set_cname/"
description: "shishi_authenticator_set_cname – API function"
---

<p>shishi_authenticator_set_cname – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_authenticator_set_cname(Shishi * handle, Shishi_asn1 authenticator, Shishi_name_type name_type, const char * cname[]);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>Shishi_asn1 authenticator</dt> 
<dd>authenticator as allocated by <b>shishi_authenticator()</b>.</dd> 
<dt>Shishi_name_type name_type</dt> 
<dd>type of principial, see Shishi_name_type, usually SHISHI_NT_UNKNOWN.</dd> 
<dt>const char * cname[]</dt> 
<dd>input array with principal name.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Set principal field in authenticator to specified value.</p> <h2>RETURN VALUE</h2>
<p>Returns SHISHI_OK iff successful.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
