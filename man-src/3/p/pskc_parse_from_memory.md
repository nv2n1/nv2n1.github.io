---
title: "pskc_parse_from_memory(3)"
name: "pskc_parse_from_memory"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pskc_parse_from_memory/"
description: "pskc_parse_from_memory – API function"
---

<p>pskc_parse_from_memory – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pskc.h&gt;
int pskc_parse_from_memory(pskc_t * container, size_t len, const char * buffer);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>pskc_t * container</dt> 
<dd>a <b>pskc_t</b> handle, from <b>pskc_init()</b>.</dd> 
<dt>size_t len</dt> 
<dd>length of <i>buffer</i>.</dd> 
<dt>const char * buffer</dt> 
<dd>XML data to parse.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will parse the XML data in <i>buffer</i> of <i>len</i> size into <i>container</i>. If <b>PSKC_PARSE_ERROR</b> is returned, parsing of some elements have failed but the <i>container</i> is still valid and contain partially parsed information. In this situation, you may continue but raise a warning.</p> <h2>RETURNS</h2>
<p>On success, <b>PSKC_OK</b> (zero) is returned, on memory allocation errors <b>PSKC_MALLOC_ERROR</b> is returned, on XML library errors <b>PSKC_XML_ERROR</b> is returned, on PSKC parse errors <b>PSKC_PARSE_ERROR</b> is returned.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;oath-toolkit-help@nongnu.org&gt;. libpskc home page: https://oath-toolkit.codeberg.page/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2026 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
