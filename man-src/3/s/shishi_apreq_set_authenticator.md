---
title: "shishi_apreq_set_authenticator(3)"
name: "shishi_apreq_set_authenticator"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_apreq_set_authenticator/"
description: "shishi_apreq_set_authenticator – API function"
---

<p>shishi_apreq_set_authenticator – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_apreq_set_authenticator(Shishi * handle, Shishi_asn1 apreq, int32_t etype, uint32_t kvno, const char * buf, size_t buflen);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>Shishi_asn1 apreq</dt> 
<dd>AP-REQ to add authenticator field to.</dd> 
<dt>int32_t etype</dt> 
<dd>encryption type used to encrypt authenticator.</dd> 
<dt>uint32_t kvno</dt> 
<dd>version of the key used to encrypt authenticator.</dd> 
<dt>const char * buf</dt> 
<dd>input array with encrypted authenticator.</dd> 
<dt>size_t buflen</dt> 
<dd>size of input array with encrypted authenticator.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Set the encrypted authenticator field in the AP-REP. The encrypted data is usually created by calling <b>shishi_encrypt()</b> on the DER encoded authenticator. To save time, you may want to use <b>shishi_apreq_add_authenticator()</b> instead, which calculates the encrypted data and calls this function in one step.</p> <h2>RETURN VALUE</h2>
<p>Returns SHISHI_OK on success.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
