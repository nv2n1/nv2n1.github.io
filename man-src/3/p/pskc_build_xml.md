---
title: "pskc_build_xml(3)"
name: "pskc_build_xml"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pskc_build_xml/"
description: "pskc_build_xml – API function"
---

<p>pskc_build_xml – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pskc.h&gt;
int pskc_build_xml(pskc_t * container, char ** out, size_t * len);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>pskc_t * container</dt> 
<dd>a <b>pskc_t</b> handle, from <b>pskc_init()</b>.</dd> 
<dt>char ** out</dt> 
<dd>pointer to output variable to hold newly allocated string.</dd> 
<dt>size_t * len</dt> 
<dd>output variable holding length of *<i>out</i>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function builds a XML file from the data in <i>container</i>. As a convenience, it also converts the XML into a string placed in the newly allocated *<i>out</i> of length <i>len</i> using <b>pskc_output()</b> with <b>PSKC_OUTPUT_XML</b>.</p> <h2>RETURNS</h2>
<p>On success, <b>PSKC_OK</b> (zero) is returned, on memory allocation errors <b>PSKC_MALLOC_ERROR</b> is returned.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;oath-toolkit-help@nongnu.org&gt;. libpskc home page: https://oath-toolkit.codeberg.page/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2026 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
