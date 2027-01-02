---
title: "shishi_principal_name(3)"
name: "shishi_principal_name"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_principal_name/"
description: "shishi_principal_name – API function"
---

<p>shishi_principal_name – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_principal_name(Shishi * handle, Shishi_asn1 namenode, const char * namefield, char ** out, size_t * outlen);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>Shishi library handle created by <b>shishi_init()</b>.</dd> 
<dt>Shishi_asn1 namenode</dt> 
<dd>ASN.1 structure with principal in <i>namefield</i>.</dd> 
<dt>const char * namefield</dt> 
<dd>name of field in <i>namenode</i> containing principal name.</dd> 
<dt>char ** out</dt> 
<dd>pointer to newly allocated, null terminated, string containing principal name. May be <b>NULL</b> (to only populate <i>outlen</i>).</dd> 
<dt>size_t * outlen</dt> 
<dd>pointer to length of <i>out</i> on output, excluding terminating null. May be <b>NULL</b> (to only populate <i>out</i>).</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Represent principal name in ASN.1 structure as null-terminated string. The string is allocated by this function, and it is the responsibility of the caller to deallocate it. Note that the output length <i>outlen</i> does not include the terminating null.</p> <h2>RETURN VALUE</h2>
<p>Returns SHISHI_OK if successful.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
