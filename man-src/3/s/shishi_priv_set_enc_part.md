---
title: "shishi_priv_set_enc_part(3)"
name: "shishi_priv_set_enc_part"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_priv_set_enc_part/"
description: "shishi_priv_set_enc_part – API function"
---

<p>shishi_priv_set_enc_part – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_priv_set_enc_part(Shishi * handle, Shishi_asn1 priv, int32_t etype, const char * encpart, size_t encpartlen);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>Shishi_asn1 priv</dt> 
<dd>priv as allocated by <b>shishi_priv()</b>.</dd> 
<dt>int32_t etype</dt> 
<dd>input encryption type to store in PRIV.</dd> 
<dt>const char * encpart</dt> 
<dd>input encrypted data to store in PRIV.</dd> 
<dt>size_t encpartlen</dt> 
<dd>size of input encrypted data to store in PRIV.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Store encrypted data in PRIV. The encrypted data is usually created by calling <b>shishi_encrypt()</b> on some application specific data using the key from the ticket that is being used. To save time, you may want to use <b>shishi_priv_build()</b> instead, which encryptes the data and calls this function in one step.</p> <h2>RETURN VALUE</h2>
<p>Returns SHISHI_OK iff successful.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
