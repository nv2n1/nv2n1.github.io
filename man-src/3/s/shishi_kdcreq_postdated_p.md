---
title: "shishi_kdcreq_postdated_p(3)"
name: "shishi_kdcreq_postdated_p"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_kdcreq_postdated_p/"
description: "shishi_kdcreq_postdated_p – API function"
---

<p>shishi_kdcreq_postdated_p – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_kdcreq_postdated_p(Shishi * handle, Shishi_asn1 kdcreq);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>Shishi_asn1 kdcreq</dt> 
<dd>KDC-REQ variable to get kdc-options field from.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Determine if KDC-Option postdated flag is set.</p>
<p>The POSTDATED option indicates that this is a request for a postdated ticket. This option will only be honored if the ticket-granting ticket on which it is based has its MAY-POSTDATE flag set. The resulting ticket will also have its INVALID flag set, and that flag may be reset by a subsequent request to the KDC after the starttime in the ticket has been reached.</p> <h2>RETURN VALUE</h2>
<p>Returns non-0 iff postdated flag is set in KDC-REQ.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
