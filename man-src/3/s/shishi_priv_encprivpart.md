---
title: "shishi_priv_encprivpart(3)"
name: "shishi_priv_encprivpart"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_priv_encprivpart/"
description: "shishi_priv_encprivpart – API function"
---

<p>shishi_priv_encprivpart – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
Shishi_asn1 shishi_priv_encprivpart(Shishi_priv * priv);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi_priv * priv</dt> 
<dd>structure that holds information about PRIV exchange</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Get ASN.1 EncPrivPart structure from PRIV exchange.</p> <h2>RETURN VALUE</h2>
<p>Returns the ASN.1 encprivpart in the PRIV exchange, or NULL if not yet set or an error occurred.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
