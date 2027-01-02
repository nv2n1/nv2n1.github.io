---
title: "shishi_cfg_clientkdcetype_set(3)"
name: "shishi_cfg_clientkdcetype_set"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_cfg_clientkdcetype_set/"
description: "shishi_cfg_clientkdcetype_set – API function"
---

<p>shishi_cfg_clientkdcetype_set – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_cfg_clientkdcetype_set(Shishi * handle, char * value);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>Shishi library handle created by <b>shishi_init()</b>.</dd> 
<dt>char * value</dt> 
<dd>String naming acceptable encryption types.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Sets the configuration option &quot;client-kdc-etypes&quot; from <i>value</i>. The string contains encryption types, integers or names, separated by comma or by whitespace. An example naming three encryption types could be:</p>
<p>aes256-cts-hmac-sha1-96 des3-cbc-sha1-kd des-cbc-md5</p> <h2>RETURN VALUE</h2>
<p>Returns <b>SHISHI_OK</b> if successful, and <b>SHISHI_INVALID_ARGUMENT</b> otherwise.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
