---
title: "shishi_kdcreq_get_padata(3)"
name: "shishi_kdcreq_get_padata"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_kdcreq_get_padata/"
description: "shishi_kdcreq_get_padata – API function"
---

<p>shishi_kdcreq_get_padata – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_kdcreq_get_padata(Shishi * handle, Shishi_asn1 kdcreq, Shishi_padata_type padatatype, char ** out, size_t * outlen);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>Shishi_asn1 kdcreq</dt> 
<dd>KDC-REQ to get PA-DATA from.</dd> 
<dt>Shishi_padata_type padatatype</dt> 
<dd>type of PA-DATA, see Shishi_padata_type.</dd> 
<dt>char ** out</dt> 
<dd>output array with newly allocated PA-DATA value.</dd> 
<dt>size_t * outlen</dt> 
<dd>size of output array with PA-DATA value.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Get pre authentication data (PA-DATA) from KDC-REQ. Pre authentication data is used to pass various information to KDC, such as in case of a SHISHI_PA_TGS_REQ padatatype the AP-REQ that authenticates the user to get the ticket.</p> <h2>RETURN VALUE</h2>
<p>Returns SHISHI_OK iff successful.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
