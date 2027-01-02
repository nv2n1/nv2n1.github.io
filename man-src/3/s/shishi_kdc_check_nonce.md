---
title: "shishi_kdc_check_nonce(3)"
name: "shishi_kdc_check_nonce"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_kdc_check_nonce/"
description: "shishi_kdc_check_nonce – API function"
---

<p>shishi_kdc_check_nonce – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_kdc_check_nonce(Shishi * handle, Shishi_asn1 kdcreq, Shishi_asn1 enckdcreppart);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>Shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>Shishi_asn1 kdcreq</dt> 
<dd>Request of type KDC-REQ.</dd> 
<dt>Shishi_asn1 enckdcreppart</dt> 
<dd>Encrypted KDC-REP part.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Verifies that <i>kdcreq</i>.req-body.nonce and <i>enckdcreppart</i>.nonce contain matching values. This is one of the steps that has to be performed when processing an exchange of KDC-REQ and KDC-REP.</p> <h2>RETURN VALUE</h2>
<p>Returns <b>SHISHI_OK</b> if successful, <b>SHISHI_NONCE_MISMATCH</b> whenever the nonces are of differing lengths (usually a sign that a buggy server truncates the nonce to 4 bytes) and the same code if the nonce values differ, or an error code otherwise.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
