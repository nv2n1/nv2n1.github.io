---
title: "shishi_ap_option2string(3)"
name: "shishi_ap_option2string"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_ap_option2string/"
description: "shishi_ap_option2string – API function"
---

<p>shishi_ap_option2string – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
const char * shishi_ap_option2string(Shishi_apoptions option);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi_apoptions option</dt> 
<dd>enumerated AP-Option type, see Shishi_apoptions.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Convert AP-Option type to AP-Option name string. Note that <i>option</i> must be just one of the AP-Option types, it cannot be an binary ORed indicating several AP-Options.</p> <h2>RETURN VALUE</h2>
<p>Returns static string with name of AP-Option that must not be deallocated, or &quot;unknown&quot; if AP-Option was not understood.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
