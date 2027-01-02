---
title: "shishi_authenticator_authorizationdata(3)"
name: "shishi_authenticator_authorizationdata"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_authenticator_authorizationdata/"
description: "shishi_authenticator_authorizationdata – API function"
---

<p>shishi_authenticator_authorizationdata – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_authenticator_authorizationdata(Shishi * handle, Shishi_asn1 authenticator, int32_t * adtype, char ** addata, size_t * addatalen, size_t nth);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>Shishi_asn1 authenticator</dt> 
<dd>authenticator as allocated by <b>shishi_authenticator()</b>.</dd> 
<dt>int32_t * adtype</dt> 
<dd>output authorization data type.</dd> 
<dt>char ** addata</dt> 
<dd>newly allocated output authorization data.</dd> 
<dt>size_t * addatalen</dt> 
<dd>on output, actual size of newly allocated authorization data.</dd> 
<dt>size_t nth</dt> 
<dd>element number of authorization-data to extract.</dd>
</dl> <h2>EXTRACT N</h2>
<p>th authorization data from authenticator. The first field is 1.</p> <h2>RETURN VALUE</h2>
<p>Returns SHISHI_OK iff successful.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
