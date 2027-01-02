---
title: "shishi_priv_process(3)"
name: "shishi_priv_process"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_priv_process/"
description: "shishi_priv_process – API function"
---

<p>shishi_priv_process – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_priv_process(Shishi_priv * priv, Shishi_key * key);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi_priv * priv</dt> 
<dd>priv as allocated by <b>shishi_priv()</b>.</dd> 
<dt>Shishi_key * key</dt> 
<dd>key to use to decrypt EncPrivPart.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Decrypt encrypted data in KRB-PRIV and set the EncPrivPart in the PRIV exchange.</p> <h2>RETURN VALUE</h2>
<p>Returns SHISHI_OK iff successful, SHISHI_PRIV_BAD_KEYTYPE if an incompatible key type is used, or SHISHI_CRYPTO_ERROR if the actual decryption failed.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
