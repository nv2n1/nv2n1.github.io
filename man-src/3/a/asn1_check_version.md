---

title: "asn1_check_version(3)"
name: "asn1_check_version"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asn1_check_version/"
description: "asn1_check_version – API function"
---

<p>asn1_check_version – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtasn1.h&gt;
const char * asn1_check_version(const char *
    req_version);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * req_version</dt> 
<dd>Required version number, or <b>NULL</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Check that the version of the library is at minimum the requested one and return the version string; return <b>NULL</b> if the condition is not satisfied. If a <b>NULL</b> is passed to this function, no check is done, but the version string is simply returned.</p>
<p>See <b>ASN1_VERSION</b> for a suitable <i>req_version</i> string.</p> <h2>RETURNS</h2>
<p>Version string of run-time library, or <b>NULL</b> if the run-time library does not meet the required version number.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006-2025 Free Software Foundation, Inc.. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>libtasn1</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>libtasn1</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info libtasn1</b></dd>
</dl>
<p>should give you access to the complete manual. As an alternative you may obtain the manual from:</p>
<dl> 
 
<dd><b>https://www.gnu.org/software/libtasn1/manual/</b></dd>
</dl>
