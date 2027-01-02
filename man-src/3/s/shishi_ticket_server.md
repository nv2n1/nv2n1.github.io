---
title: "shishi_ticket_server(3)"
name: "shishi_ticket_server"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_ticket_server/"
description: "shishi_ticket_server – API function"
---

<p>shishi_ticket_server – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_ticket_server(Shishi * handle, Shishi_asn1 ticket, char ** server, size_t * serverlen);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>Shishi library handle create by <b>shishi_init()</b>.</dd> 
<dt>Shishi_asn1 ticket</dt> 
<dd>ASN.1 Ticket variable to get server name from.</dd> 
<dt>char ** server</dt> 
<dd>pointer to newly allocated zero terminated string containing principal name. May be <b>NULL</b> (to only populate <i>serverlen</i>).</dd> 
<dt>size_t * serverlen</dt> 
<dd>pointer to length of <i>server</i> on output, excluding terminating zero. May be <b>NULL</b> (to only populate <i>server</i>).</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Represent server principal name in Ticket as zero-terminated string. The string is allocate by this function, and it is the responsibility of the caller to deallocate it. Note that the output length <i>serverlen</i> does not include the terminating zero.</p> <h2>RETURN VALUE</h2>
<p>Returns SHISHI_OK iff successful.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
