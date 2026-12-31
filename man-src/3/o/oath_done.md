---
title: "oath_done(3)"
name: "oath_done"
section: "3"
letter: "o"
url: "/docs/linux/man/3-oath_done/"
description: "oath_done – API function"
---

<p>oath_done – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;oath.h&gt;
int oath_done( void);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt> void</dt> 

</dl> <h2>DESCRIPTION</h2>
<p>This function deinitializes the OATH library, which were initialized using <b>oath_init()</b>. After calling this function, no other OATH library function may be called except for to re-initialize the library using <b>oath_init()</b>.</p> <h2>RETURNS</h2>
<p>On success, <b>OATH_OK</b> (zero) is returned, otherwise an error code is returned.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;oath-toolkit-help@nongnu.org&gt;. liboath home page: https://oath-toolkit.codeberg.page/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2026 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
