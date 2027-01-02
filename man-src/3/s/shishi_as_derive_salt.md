---
title: "shishi_as_derive_salt(3)"
name: "shishi_as_derive_salt"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_as_derive_salt/"
description: "shishi_as_derive_salt – API function"
---

<p>shishi_as_derive_salt – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_as_derive_salt(Shishi * handle, Shishi_asn1 asreq, Shishi_asn1 asrep, char ** salt, size_t * saltlen);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>Shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>Shishi_asn1 asreq</dt> 
<dd>Input AS-REQ variable.</dd> 
<dt>Shishi_asn1 asrep</dt> 
<dd>Input AS-REP variable.</dd> 
<dt>char ** salt</dt> 
<dd>Returned pointer to newly allocated output array.</dd> 
<dt>size_t * saltlen</dt> 
<dd>Pointer to integer, returning size of output array.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Computes the salt that should be used when deriving a key via <b>shishi_string_to_key()</b> for an AS exchange. Currently this searches for PA-DATA of type <b>SHISHI_PA_PW_SALT</b> in the AS-REP provided by <i>asrep</i>, and if present returns it. Otherwise the salt is composed from the client name and the realm, both are extracted from the request <i>asreq</i>.</p> <h2>RETURN VALUE</h2>
<p>Returns <b>SHISHI_OK</b> if successful. Failure conditions include various ASN.1 issues.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
