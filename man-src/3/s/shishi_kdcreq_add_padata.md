---
title: "shishi_kdcreq_add_padata(3)"
name: "shishi_kdcreq_add_padata"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_kdcreq_add_padata/"
description: "shishi_kdcreq_add_padata – API function"
---

<p>shishi_kdcreq_add_padata – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_kdcreq_add_padata(Shishi * handle, Shishi_asn1 kdcreq, int padatatype, const char * data, size_t datalen);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>Shishi_asn1 kdcreq</dt> 
<dd>KDC-REQ to add PA-DATA to.</dd> 
<dt>int padatatype</dt> 
<dd>type of PA-DATA, see Shishi_padata_type.</dd> 
<dt>const char * data</dt> 
<dd>input array with PA-DATA value.</dd> 
<dt>size_t datalen</dt> 
<dd>size of input array with PA-DATA value.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Add new pre authentication data (PA-DATA) to KDC-REQ. This is used to pass various information to KDC, such as in case of a SHISHI_PA_TGS_REQ padatatype the AP-REQ that authenticates the user to get the ticket. (But also see <b>shishi_kdcreq_add_padata_tgs()</b> which takes an AP-REQ directly.)</p> <h2>RETURN VALUE</h2>
<p>Returns SHISHI_OK iff successful.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
