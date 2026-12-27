---
title: "pskc_global_done(3)"
name: "pskc_global_done"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pskc_global_done/"
description: "pskc_global_done – API function"
---

<p>pskc_global_done – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pskc.h&gt;
void pskc_global_done( void);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt> void</dt> 

</dl> <h2>DESCRIPTION</h2>
<p>This function deinitializes the PSKC library, which were initialized using <b>pskc_global_init()</b>. After calling this function, no other PSKC library function may be called except for to re-initialize the library using <b>pskc_global_init()</b>.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;oath-toolkit-help@nongnu.org&gt;. libpskc home page: https://oath-toolkit.codeberg.page/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2026 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
