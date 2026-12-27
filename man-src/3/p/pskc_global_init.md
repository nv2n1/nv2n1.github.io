---
title: "pskc_global_init(3)"
name: "pskc_global_init"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pskc_global_init/"
description: "pskc_global_init – API function"
---

<p>pskc_global_init – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pskc.h&gt;
int pskc_global_init( void);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt> void</dt> 

</dl> <h2>DESCRIPTION</h2>
<p>This function initializes the PSKC library. Every user of this library needs to call this function before using other functions. You should call <b>pskc_global_done()</b> when use of the PSKC library is no longer needed.</p> <h2>RETURNS</h2>
<p>On success, <b>PSKC_OK</b> (zero) is returned, otherwise an error code is returned.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;oath-toolkit-help@nongnu.org&gt;. libpskc home page: https://oath-toolkit.codeberg.page/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2026 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
