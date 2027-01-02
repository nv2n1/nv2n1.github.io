---
title: "shishi_encticketpart_transited_set(3)"
name: "shishi_encticketpart_transited_set"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_encticketpart_transited_set/"
description: "shishi_encticketpart_transited_set – API function"
---

<p>shishi_encticketpart_transited_set – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_encticketpart_transited_set(Shishi * handle, Shishi_asn1 encticketpart, int32_t trtype, const char * trdata, size_t trdatalen);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>Shishi_asn1 encticketpart</dt> 
<dd>input EncTicketPart variable.</dd> 
<dt>int32_t trtype</dt> 
<dd>transitedencoding type, e.g. SHISHI_TR_DOMAIN_X500_COMPRESS.</dd> 
<dt>const char * trdata</dt> 
<dd>actual transited realm data.</dd> 
<dt>size_t trdatalen</dt> 
<dd>length of actual transited realm data.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Set the EncTicketPart.transited field to supplied value.</p> <h2>RETURN VALUE</h2>
<p>Returns <b>SHISHI_OK</b> iff successful.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
