---
title: "shishi_kdcreq_till(3)"
name: "shishi_kdcreq_till"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_kdcreq_till/"
description: "shishi_kdcreq_till – API function"
---

<p>shishi_kdcreq_till – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_kdcreq_till(Shishi * handle, Shishi_asn1 kdcreq, char ** till, size_t * tilllen);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>Shishi library handle created by <b>shishi_init()</b>.</dd> 
<dt>Shishi_asn1 kdcreq</dt> 
<dd>KDC-REQ variable to get endtime from.</dd> 
<dt>char ** till</dt> 
<dd>pointer to newly allocated null terminated string containing &quot;till&quot; field with generalized time. May be passed as <b>NULL</b> to only populate <i>tilllen</i>.</dd> 
<dt>size_t * tilllen</dt> 
<dd>pointer to length of <i>till</i> for output, excluding the terminating null. Set to <b>NULL</b>, only <i>till</i> is populated.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Get &quot;till&quot; field, i.e., &quot;endtime&quot;, in KDC-REQ as a null-terminated string. The string is typically 15 characters long and is allocated by this function. It is the responsibility of the caller to deallocate it. Note that the output length <i>tilllen</i> does not include the terminating zero.</p> <h2>RETURN VALUE</h2>
<p>Returns SHISHI_OK iff successful.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
