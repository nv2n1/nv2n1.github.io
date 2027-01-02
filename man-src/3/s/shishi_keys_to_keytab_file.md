---
title: "shishi_keys_to_keytab_file(3)"
name: "shishi_keys_to_keytab_file"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_keys_to_keytab_file/"
description: "shishi_keys_to_keytab_file – API function"
---

<p>shishi_keys_to_keytab_file – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_keys_to_keytab_file(Shishi * handle, Shishi_keys * keys, const char * filename);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>Shishi_keys * keys</dt> 
<dd>keyset to write.</dd> 
<dt>const char * filename</dt> 
<dd>name of file to write.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Write keys to a MIT keytab data structure.</p>
<p>The format of keytab's is proprietary, and this function writes the 0x0502 format. See the section The MIT Kerberos Keytab Binary File Format in the Shishi manual for a description of the reverse-engineered format.</p> <h2>RETURNS</h2>
<p><b>SHISHI_FOPEN_ERROR</b> if there is a problem opening <i>filename</i> for writing, <b>SHISHI_IO_ERROR</b> if there is problem writing the file, and <b>SHISHI_OK</b> on success.</p> <h2>SINCE</h2>
<p>0.0.42</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
