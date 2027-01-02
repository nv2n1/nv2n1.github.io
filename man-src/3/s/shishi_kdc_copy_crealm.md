---
title: "shishi_kdc_copy_crealm(3)"
name: "shishi_kdc_copy_crealm"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_kdc_copy_crealm/"
description: "shishi_kdc_copy_crealm – API function"
---

<p>shishi_kdc_copy_crealm – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_kdc_copy_crealm(Shishi * handle, Shishi_asn1 kdcrep, Shishi_asn1 encticketpart);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>Shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>Shishi_asn1 kdcrep</dt> 
<dd>KDC-REP where the field &quot;crealm&quot; is updated.</dd> 
<dt>Shishi_asn1 encticketpart</dt> 
<dd>EncTicketPart providing &quot;crealm&quot; field.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Reads the field &quot;crealm&quot; from the ticket <i>encticketpart</i> and copies the value into the reply <i>kdcrep</i>.</p> <h2>RETURN VALUE</h2>
<p>Returns <b>SHISHI_OK</b> if successful, and ASN.1 failures otherwise.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
