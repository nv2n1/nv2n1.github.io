---
title: "shishi_ap_authenticator_cksumdata_set(3)"
name: "shishi_ap_authenticator_cksumdata_set"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_ap_authenticator_cksumdata_set/"
description: "shishi_ap_authenticator_cksumdata_set – API function"
---

<p>shishi_ap_authenticator_cksumdata_set – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
void shishi_ap_authenticator_cksumdata_set(Shishi_ap * ap, const char * authenticatorcksumdata, size_t authenticatorcksumdatalen);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi_ap * ap</dt> 
<dd>structure that holds information about AP exchange</dd> 
<dt>const char * authenticatorcksumdata</dt> 
<dd>input array with data to compute checksum on and store in Authenticator in AP-REQ.</dd> 
<dt>size_t authenticatorcksumdatalen</dt> 
<dd>length of input array with data to compute checksum on and store in Authenticator in AP-REQ.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Set the Authenticator Checksum Data in the AP exchange. This is the data that will be checksumed, and the checksum placed in the checksum field. It is not the actual checksum field. See also shishi_ap_authenticator_cksumraw_set.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
