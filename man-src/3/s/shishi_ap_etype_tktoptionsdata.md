---
title: "shishi_ap_etype_tktoptionsdata(3)"
name: "shishi_ap_etype_tktoptionsdata"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_ap_etype_tktoptionsdata/"
description: "shishi_ap_etype_tktoptionsdata – API function"
---

<p>shishi_ap_etype_tktoptionsdata – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_ap_etype_tktoptionsdata(Shishi * handle, Shishi_ap ** ap, int32_t etype, Shishi_tkt * tkt, int options, const char * data, size_t len);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>Shishi_ap ** ap</dt> 
<dd>pointer to new structure that holds information about AP exchange</dd> 
<dt>int32_t etype</dt> 
<dd>encryption type of newly generated random subkey.</dd> 
<dt>Shishi_tkt * tkt</dt> 
<dd>ticket to set in newly created AP.</dd> 
<dt>int options</dt> 
<dd>AP-REQ options to set in newly created AP.</dd> 
<dt>const char * data</dt> 
<dd>input array with data to checksum in Authenticator.</dd> 
<dt>size_t len</dt> 
<dd>length of input array with data to checksum in Authenticator.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Create a new AP exchange using <b>shishi_ap()</b>, and set the ticket, AP-REQ apoptions and the Authenticator checksum data using <b>shishi_ap_set_tktoptionsdata()</b>. A random session key is added to the authenticator, using the same keytype as the ticket.</p> <h2>RETURN VALUE</h2>
<p>Returns SHISHI_OK iff successful.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
