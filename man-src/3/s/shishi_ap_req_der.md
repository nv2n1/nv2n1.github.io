---
title: "shishi_ap_req_der(3)"
name: "shishi_ap_req_der"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_ap_req_der/"
description: "shishi_ap_req_der – API function"
---

<p>shishi_ap_req_der – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_ap_req_der(Shishi_ap * ap, char ** out, size_t * outlen);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi_ap * ap</dt> 
<dd>structure that holds information about AP exchange</dd> 
<dt>char ** out</dt> 
<dd>pointer to output array with der encoding of AP-REQ.</dd> 
<dt>size_t * outlen</dt> 
<dd>pointer to length of output array with der encoding of AP-REQ.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Build AP-REQ using <b>shishi_ap_req_build()</b> and DER encode it. <i>out</i> is allocated by this function, and it is the responsibility of caller to deallocate it.</p> <h2>RETURN VALUE</h2>
<p>Returns SHISHI_OK iff successful.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
