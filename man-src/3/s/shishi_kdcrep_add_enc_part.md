---
title: "shishi_kdcrep_add_enc_part(3)"
name: "shishi_kdcrep_add_enc_part"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_kdcrep_add_enc_part/"
description: "shishi_kdcrep_add_enc_part – API function"
---

<p>shishi_kdcrep_add_enc_part – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_kdcrep_add_enc_part(Shishi * handle, Shishi_asn1 kdcrep, Shishi_key * key, int keyusage, Shishi_asn1 enckdcreppart);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>Shishi_asn1 kdcrep</dt> 
<dd>KDC-REP to add enc-part field to.</dd> 
<dt>Shishi_key * key</dt> 
<dd>key used to encrypt enc-part.</dd> 
<dt>int keyusage</dt> 
<dd>key usage to use, normally SHISHI_KEYUSAGE_ENCASREPPART, SHISHI_KEYUSAGE_ENCTGSREPPART_SESSION_KEY or SHISHI_KEYUSAGE_ENCTGSREPPART_AUTHENTICATOR_KEY.</dd> 
<dt>Shishi_asn1 enckdcreppart</dt> 
<dd>EncKDCRepPart to add.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Encrypts DER encoded EncKDCRepPart using key and stores it in the KDC-REP.</p> <h2>RETURN VALUE</h2>
<p>Returns SHISHI_OK iff successful.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
