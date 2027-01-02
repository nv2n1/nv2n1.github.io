---
title: "shishi_ap_authenticator_cksumraw_set(3)"
name: "shishi_ap_authenticator_cksumraw_set"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_ap_authenticator_cksumraw_set/"
description: "shishi_ap_authenticator_cksumraw_set – API function"
---

<p>shishi_ap_authenticator_cksumraw_set – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
void shishi_ap_authenticator_cksumraw_set(Shishi_ap * ap, int32_t authenticatorcksumtype, const char * authenticatorcksumraw, size_t authenticatorcksumrawlen);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi_ap * ap</dt> 
<dd>structure that holds information about AP exchange</dd> 
<dt>int32_t authenticatorcksumtype</dt> 
<dd>authenticator checksum type to set in AP.</dd> 
<dt>const char * authenticatorcksumraw</dt> 
<dd>input array with authenticator checksum field value to set in Authenticator in AP-REQ.</dd> 
<dt>size_t authenticatorcksumrawlen</dt> 
<dd>length of input array with authenticator checksum field value to set in Authenticator in AP-REQ.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Set the Authenticator Checksum Data in the AP exchange. This is the actual checksum field, not data to compute checksum on and then store in the checksum field. See also shishi_ap_authenticator_cksumdata_set.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
