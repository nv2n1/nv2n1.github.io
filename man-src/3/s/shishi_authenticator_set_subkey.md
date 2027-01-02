---
title: "shishi_authenticator_set_subkey(3)"
name: "shishi_authenticator_set_subkey"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_authenticator_set_subkey/"
description: "shishi_authenticator_set_subkey – API function"
---

<p>shishi_authenticator_set_subkey – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_authenticator_set_subkey(Shishi * handle, Shishi_asn1 authenticator, int32_t subkeytype, const char * subkey, size_t subkeylen);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>Shishi_asn1 authenticator</dt> 
<dd>authenticator as allocated by <b>shishi_authenticator()</b>.</dd> 
<dt>int32_t subkeytype</dt> 
<dd>input subkey type to store in authenticator.</dd> 
<dt>const char * subkey</dt> 
<dd>input subkey data to store in authenticator.</dd> 
<dt>size_t subkeylen</dt> 
<dd>size of input subkey data to store in authenticator.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Store subkey value in authenticator. A subkey is usually created by calling <b>shishi_key_random()</b> using the default encryption type of the key from the ticket that is being used. To save time, you may want to use <b>shishi_authenticator_add_subkey()</b> instead, which calculates the subkey and calls this function in one step.</p> <h2>RETURN VALUE</h2>
<p>Returns SHISHI_OK iff successful.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
