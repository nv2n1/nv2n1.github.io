---
title: "shishi_as_rep_process(3)"
name: "shishi_as_rep_process"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_as_rep_process/"
description: "shishi_as_rep_process – API function"
---

<p>shishi_as_rep_process – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_as_rep_process(Shishi_as * as, Shishi_key * key, const char * password);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi_as * as</dt> 
<dd>structure that holds information about AS exchange</dd> 
<dt>Shishi_key * key</dt> 
<dd>user's key, used to encrypt the encrypted part of the AS-REP.</dd> 
<dt>const char * password</dt> 
<dd>user's password, used if key is NULL.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Process new AS-REP and set ticket. The key is used to decrypt the AP-REP. If both key and password is NULL, the user is queried for it.</p> <h2>RETURN VALUE</h2>
<p>Returns SHISHI_OK iff successful.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
