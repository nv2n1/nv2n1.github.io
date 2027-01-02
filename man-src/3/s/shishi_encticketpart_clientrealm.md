---
title: "shishi_encticketpart_clientrealm(3)"
name: "shishi_encticketpart_clientrealm"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_encticketpart_clientrealm/"
description: "shishi_encticketpart_clientrealm – API function"
---

<p>shishi_encticketpart_clientrealm – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_encticketpart_clientrealm(Shishi * handle, Shishi_asn1 encticketpart, char ** client, size_t * clientlen);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>Shishi library handle create by <b>shishi_init()</b>.</dd> 
<dt>Shishi_asn1 encticketpart</dt> 
<dd>EncTicketPart variable to get client name and realm from.</dd> 
<dt>char ** client</dt> 
<dd>pointer to newly allocated zero terminated string containing principal name and realm. May be <b>NULL</b> (to only populate <i>clientlen</i>).</dd> 
<dt>size_t * clientlen</dt> 
<dd>pointer to length of <i>client</i> on output, excluding terminating zero. May be <b>NULL</b> (to only populate <i>client</i>).</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Convert cname and realm fields from EncTicketPart to printable principal name format. The string is allocate by this function, and it is the responsibility of the caller to deallocate it. Note that the output length <i>clientlen</i> does not include the terminating zero.</p> <h2>RETURN VALUE</h2>
<p>Returns SHISHI_OK iff successful.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
