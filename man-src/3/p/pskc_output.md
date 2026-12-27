---
title: "pskc_output(3)"
name: "pskc_output"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pskc_output/"
description: "pskc_output – API function"
---

<p>pskc_output – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pskc.h&gt;
int pskc_output(pskc_t * container, pskc_output_formats_t format, char ** out, size_t * len);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>pskc_t * container</dt> 
<dd>a <b>pskc_t</b> handle, from <b>pskc_init()</b>.</dd> 
<dt>pskc_output_formats_t format</dt> 
<dd>an <b>pskc_output_formats_t</b> enumeration type indicating format.</dd> 
<dt>char ** out</dt> 
<dd>pointer to output variable holding newly allocated string.</dd> 
<dt>size_t * len</dt> 
<dd>pointer to output variable hold length of *<i>out</i>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Convert PSKC data to a serialized string of the indicated type. This is usually used to convert the PSKC data to some human readable form.</p> <h2>RETURNS</h2>
<p><b>PSKC_OK</b> on success, or an error code.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;oath-toolkit-help@nongnu.org&gt;. libpskc home page: https://oath-toolkit.codeberg.page/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2026 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
