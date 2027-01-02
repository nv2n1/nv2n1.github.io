---
title: "shishi_key_print(3)"
name: "shishi_key_print"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_key_print/"
description: "shishi_key_print – API function"
---

<p>shishi_key_print – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_key_print(Shishi * handle, FILE * fh, const Shishi_key * key);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>Shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>FILE * fh</dt> 
<dd>File handle open for writing.</dd> 
<dt>const Shishi_key * key</dt> 
<dd>Key to print.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Prints an ASCII representation of a key structure <i>key</i> to the file descriptor <i>fh</i>. Example output:</p>
<p>-----BEGIN SHISHI KEY-----</p> <h2>KEYTYPE</h2>
<p>18 (aes256-cts-hmac-sha1-96)</p> <h2>PRINCIPAL</h2>
<p>host/latte.josefsson.org</p> <h2>REALM</h2>
<p>JOSEFSSON.ORG Key-Version-Number: 1</p> <h2>TIMESTAMP</h2>
<p>20130420150337Z</p>
<p>P1QdeW/oSiag/bTyVEBAY2msiGSTmgLXlopuCKoppDs= -----END SHISHI KEY-----</p> <h2>RETURN VALUE</h2>
<p>Returns <b>SHISHI_OK</b> if successful. The only failure is <b>SHISHI_MALLOC_ERROR</b>.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
