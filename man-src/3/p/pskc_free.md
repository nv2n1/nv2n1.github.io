---
title: "pskc_free(3)"
name: "pskc_free"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pskc_free/"
description: "pskc_free – API function"
---

<p>pskc_free – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pskc.h&gt;
void pskc_free(void * ptr);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>void * ptr</dt> 
<dd>memory region to deallocate, or NULL.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Deallocates memory region by calling <b>free()</b>. If <i>ptr</i> is NULL no operation is performed.</p>
<p>This function is necessary on Windows, where different parts of the same application may use different memory heaps.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;oath-toolkit-help@nongnu.org&gt;. libpskc home page: https://oath-toolkit.codeberg.page/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2026 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
