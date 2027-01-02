---
title: "shishi_kdcreq_sendrecv_hint(3)"
name: "shishi_kdcreq_sendrecv_hint"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_kdcreq_sendrecv_hint/"
description: "shishi_kdcreq_sendrecv_hint – API function"
---

<p>shishi_kdcreq_sendrecv_hint – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_kdcreq_sendrecv_hint(Shishi * handle, Shishi_asn1 kdcreq, Shishi_asn1 * kdcrep, Shishi_tkts_hint * hint);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>Shishi library handle created by <b>shishi_init()</b>.</dd> 
<dt>Shishi_asn1 kdcreq</dt> 
<dd>Input variable with a prepared AS-REQ.</dd> 
<dt>Shishi_asn1 * kdcrep</dt> 
<dd>Output pointer variable for decoded AS-REP.</dd> 
<dt>Shishi_tkts_hint * hint</dt> 
<dd>Input <b>Shishi_tkts_hint</b> structure with flags.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Sends a request to KDC, and receives the response. The provided request <i>kdcreq</i> and the hints structure <i>hint</i>, together determine transmitted data. On reception the reply is decoded as AS-REP into <i>kdcrep</i>.</p> <h2>RETURN VALUE</h2>
<p>Return code is <b>SHISHI_OK</b> on success, <b>SHISHI_KDC_TIMEOUT</b> on timeouts, <b>SHISHI_ASN1_ERROR</b> on translation errors, and <b>SHISHI_GOT_KRBERROR</b> for other corruptions.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
