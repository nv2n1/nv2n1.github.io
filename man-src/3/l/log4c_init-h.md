---
title: "log4c_init.h(3)"
name: "log4c_init-h"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log4c_init-h/"
description: "init.h – log4c constructors and destructors"
---

<p>init.h – log4c constructors and destructors</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;log4c/defs.h&gt;
#include &lt;stdio.h&gt;</code></pre><h3>Functions</h3><pre><code>int log4c_init (void)
int log4c_fini (void)</code></pre><h2>Detailed Description</h2>
<p>log4c constructors and destructors</p>

 <h2>Function Documentation</h2> <h3>int log4c_fini (void )</h3>
<p>destructor</p>

<p><b>Returns</b></p>
<p>0 for success</p>
<p>References <b>log4c_appender_types_free()</b>, and <b>log4c_layout_types_free()</b>.</p> <h3>int log4c_init (void )</h3>
<p>constructor</p>

<p><b>Returns</b></p>
<p>0 for success</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for log4c from the source code.</p>
