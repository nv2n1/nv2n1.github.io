---
title: "shishi_ap_authenticator_cksumdata(3)"
name: "shishi_ap_authenticator_cksumdata"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_ap_authenticator_cksumdata/"
description: "shishi_ap_authenticator_cksumdata – API function"
---

<p>shishi_ap_authenticator_cksumdata – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_ap_authenticator_cksumdata(Shishi_ap * ap, char * out, size_t * len);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi_ap * ap</dt> 
<dd>structure that holds information about AP exchange</dd> 
<dt>char * out</dt> 
<dd>output array that holds authenticator checksum data.</dd> 
<dt>size_t * len</dt> 
<dd>on input, maximum length of output array that holds authenticator checksum data, on output actual length of output array that holds authenticator checksum data.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Get checksum data from Authenticator.</p> <h2>RETURN VALUE</h2>
<p>Returns <b>SHISHI_OK</b> if successful, or <b>SHISHI_TOO_SMALL_BUFFER</b> if buffer provided was too small (then <i>len</i> will hold necessary buffer size).</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
