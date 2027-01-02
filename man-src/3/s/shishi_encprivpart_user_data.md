---
title: "shishi_encprivpart_user_data(3)"
name: "shishi_encprivpart_user_data"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_encprivpart_user_data/"
description: "shishi_encprivpart_user_data – API function"
---

<p>shishi_encprivpart_user_data – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_encprivpart_user_data(Shishi * handle, Shishi_asn1 encprivpart, char ** userdata, size_t * userdatalen);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>Shishi_asn1 encprivpart</dt> 
<dd>encprivpart as allocated by <b>shishi_priv()</b>.</dd> 
<dt>char ** userdata</dt> 
<dd>output array with newly allocated user data from KRB-PRIV.</dd> 
<dt>size_t * userdatalen</dt> 
<dd>output size of output user data buffer.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Read user data value from KRB-PRIV. <i>userdata</i> is allocated by this function, and it is the responsibility of caller to deallocate it.</p> <h2>RETURN VALUE</h2>
<p>Returns SHISHI_OK iff successful.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
