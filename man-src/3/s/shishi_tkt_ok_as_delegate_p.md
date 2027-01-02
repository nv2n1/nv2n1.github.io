---
title: "shishi_tkt_ok_as_delegate_p(3)"
name: "shishi_tkt_ok_as_delegate_p"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_tkt_ok_as_delegate_p/"
description: "shishi_tkt_ok_as_delegate_p – API function"
---

<p>shishi_tkt_ok_as_delegate_p – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_tkt_ok_as_delegate_p(Shishi_tkt * tkt);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi_tkt * tkt</dt> 
<dd>input variable with ticket info.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Determine if ticket is ok as delegated ticket.</p>
<p>The copy of the ticket flags in the encrypted part of the KDC reply may have the OK-AS-DELEGATE flag set to indicates to the client that the server specified in the ticket has been determined by policy of the realm to be a suitable recipient of delegation. A client can use the presence of this flag to help it make a decision whether to delegate credentials (either grant a proxy or a forwarded ticket- granting ticket) to this server. It is acceptable to ignore the value of this flag. When setting this flag, an administrator should consider the security and placement of the server on which the service will run, as well as whether the service requires the use of delegated credentials.</p> <h2>RETURN VALUE</h2>
<p>Returns non-0 iff ok-as-delegate flag is set in ticket.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
