---
title: "shishi_kdcreq_renewable_ok_p(3)"
name: "shishi_kdcreq_renewable_ok_p"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_kdcreq_renewable_ok_p/"
description: "shishi_kdcreq_renewable_ok_p – API function"
---

<p>shishi_kdcreq_renewable_ok_p – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_kdcreq_renewable_ok_p(Shishi * handle, Shishi_asn1 kdcreq);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>Shishi_asn1 kdcreq</dt> 
<dd>KDC-REQ variable to get kdc-options field from.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Determine if KDC-Option renewable-ok flag is set.</p>
<p>The RENEWABLE-OK option indicates that a renewable ticket will be acceptable if a ticket with the requested life cannot otherwise be provided. If a ticket with the requested life cannot be provided, then a renewable ticket may be issued with a renew-till equal to the requested endtime. The value of the renew-till field may still be limited by local limits, or limits selected by the individual principal or server.</p> <h2>RETURN VALUE</h2>
<p>Returns non-0 iff renewable-ok flag is set in KDC-REQ.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
