---
title: "pskc_global_log(3)"
name: "pskc_global_log"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pskc_global_log/"
description: "pskc_global_log – API function"
---

<p>pskc_global_log – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pskc.h&gt;
void pskc_global_log(pskc_log_func log_func);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>pskc_log_func log_func</dt> 
<dd>new global <b>pskc_log_func</b> log function to use.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Enable global debug logging function. The function will be invoked by the library when it wishes to print various debug information.</p>
<p><i>pskc_log_func</i> is of the form, void (*pskc_log_func) (const char *msg);</p>
<p>The application may use this to provide a debug mode with trace information for the user.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;oath-toolkit-help@nongnu.org&gt;. libpskc home page: https://oath-toolkit.codeberg.page/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2026 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
