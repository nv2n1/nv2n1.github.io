---
title: "shishi_ap_tktoptionsasn1usage(3)"
name: "shishi_ap_tktoptionsasn1usage"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_ap_tktoptionsasn1usage/"
description: "shishi_ap_tktoptionsasn1usage – API function"
---

<p>shishi_ap_tktoptionsasn1usage – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_ap_tktoptionsasn1usage(Shishi * handle, Shishi_ap ** ap, Shishi_tkt * tkt, int options, Shishi_asn1 node, const char * field, int authenticatorcksumkeyusage, int authenticatorkeyusage);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>Shishi_ap ** ap</dt> 
<dd>pointer to new structure that holds information about AP exchange</dd> 
<dt>Shishi_tkt * tkt</dt> 
<dd>ticket to set in newly created AP.</dd> 
<dt>int options</dt> 
<dd>AP-REQ options to set in newly created AP.</dd> 
<dt>Shishi_asn1 node</dt> 
<dd>input ASN.1 structure to store as authenticator checksum data.</dd> 
<dt>const char * field</dt> 
<dd>field in ASN.1 structure to use.</dd> 
<dt>int authenticatorcksumkeyusage</dt> 
<dd>key usage for checksum in authenticator.</dd> 
<dt>int authenticatorkeyusage</dt> 
<dd>key usage for authenticator.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Create a new AP exchange using <b>shishi_ap()</b>, and set ticket, options and authenticator checksum data from the DER encoding of the ASN.1 field using <b>shishi_ap_set_tktoptionsasn1usage()</b>. A random session key is added to the authenticator, using the same keytype as the ticket.</p> <h2>RETURN VALUE</h2>
<p>Returns SHISHI_OK iff successful.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
