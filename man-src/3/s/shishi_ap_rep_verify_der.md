---
title: "shishi_ap_rep_verify_der(3)"
name: "shishi_ap_rep_verify_der"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_ap_rep_verify_der/"
description: "shishi_ap_rep_verify_der – API function"
---

<p>shishi_ap_rep_verify_der – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_ap_rep_verify_der(Shishi_ap * ap, char * der, size_t derlen);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi_ap * ap</dt> 
<dd>structure that holds information about AP exchange</dd> 
<dt>char * der</dt> 
<dd>input array with DER encoded AP-REP.</dd> 
<dt>size_t derlen</dt> 
<dd>length of input array with DER encoded AP-REP.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>DER decode AP-REP and set it in AP exchange using <b>shishi_ap_rep_der_set()</b> and verify it using <b>shishi_ap_rep_verify()</b>.</p> <h2>RETURN VALUE</h2>
<p>Returns SHISHI_OK, SHISHI_APREP_VERIFY_FAILED or an error.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
