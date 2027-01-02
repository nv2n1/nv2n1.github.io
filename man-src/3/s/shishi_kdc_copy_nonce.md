---
title: "shishi_kdc_copy_nonce(3)"
name: "shishi_kdc_copy_nonce"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_kdc_copy_nonce/"
description: "shishi_kdc_copy_nonce – API function"
---

<p>shishi_kdc_copy_nonce – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_kdc_copy_nonce(Shishi * handle, Shishi_asn1 kdcreq, Shishi_asn1 enckdcreppart);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>Shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>Shishi_asn1 kdcreq</dt> 
<dd>KDC-REQ providing &quot;nonce&quot; field.</dd> 
<dt>Shishi_asn1 enckdcreppart</dt> 
<dd>EncKDCRepPart where &quot;nonce&quot; field is updated.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Sets the field &quot;nonce&quot; in <i>enckdcreppart</i> to a value retrieved from the corresponding field in <i>kdcreq</i>.</p> <h2>RETURN VALUE</h2>
<p>Returns <b>SHISHI_OK</b> if successful.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
