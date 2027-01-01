---
title: "log4c_load(3)"
name: "log4c_load"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log4c_load/"
description: "rc.h – log4c resource configuration"
---

<p>rc.h – log4c resource configuration</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;log4c/defs.h&gt;</code></pre><h3>Data Structures</h3><p>struct log4c_rc_t resource configuration object</p><h3>Functions</h3><pre><code>int log4c_load (const char *a_filename)</code></pre><h3>Variables</h3><p>log4c_rc_t *const log4c_rc</p><h2>Detailed Description</h2>
<p>log4c resource configuration</p>

 <h2>Function Documentation</h2> <h3>int log4c_load (const char * a_filename)</h3>
<p>load log4c resource configuration file</p>

<p><b>Parameters</b></p>
<p><i>a_filename</i> name of file to load</p> <h2>Variable Documentation</h2> <h3><b>log4c_rc_t</b>* const log4c_rc</h3>
<p>default log4c resource configuration object</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for log4c from the source code.</p>
