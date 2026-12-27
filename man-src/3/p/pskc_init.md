---
title: "pskc_init(3)"
name: "pskc_init"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pskc_init/"
description: "pskc_init – API function"
---

<p>pskc_init – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pskc.h&gt;
int pskc_init(pskc_t ** container);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>pskc_t ** container</dt> 
<dd>pointer to a <b>pskc_t</b> handle to initialize.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function initializes the PSKC <i>container</i> handle. The memory allocate can be released by calling <b>pskc_done()</b>.</p> <h2>RETURNS</h2>
<p>On success, <b>PSKC_OK</b> (zero) is returned, on memory allocation errors <b>PSKC_MALLOC_ERROR</b> is returned.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;oath-toolkit-help@nongnu.org&gt;. libpskc home page: https://oath-toolkit.codeberg.page/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2026 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
