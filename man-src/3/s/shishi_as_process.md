---
title: "shishi_as_process(3)"
name: "shishi_as_process"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_as_process/"
description: "shishi_as_process – API function"
---

<p>shishi_as_process – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_as_process(Shishi * handle, Shishi_asn1 asreq, Shishi_asn1 asrep, const char * string, Shishi_asn1 * enckdcreppart);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>Shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>Shishi_asn1 asreq</dt> 
<dd>Input variable holding the transmitted KDC-REQ.</dd> 
<dt>Shishi_asn1 asrep</dt> 
<dd>Input variable holding the received KDC-REP.</dd> 
<dt>const char * string</dt> 
<dd>Input variable with a null terminated password.</dd> 
<dt>Shishi_asn1 * enckdcreppart</dt> 
<dd>Output variable returning a new EncKDCRepPart.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Processes an AS client exchange and returns the decrypted EncKDCRepPart, holding details about the received ticket. This function simply derives the encryption key from the password, and then calls <b>shishi_kdc_process()</b>.</p> <h2>RETURN VALUE</h2>
<p>Returns <b>SHISHI_OK</b> if the AS client exchange was successful. Multiple failure conditions are possible.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
