---
title: "avr_errno(3)"
name: "avr_errno"
section: "3"
letter: "a"
url: "/docs/linux/man/3-avr_errno/"
description: "avr_errno – <errno.h>: System Errors"
---

<p>avr_errno – &lt;errno.h&gt;: System Errors</p> <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define EDOM 33
#define ERANGE 34</code></pre><h3>Variables</h3><p>int errno</p><h2>Detailed Description</h2>
<pre>#include &lt;errno.h&gt;
</pre>
<p>Some functions in the library set the global variable errno when an error occurs. The file, &lt;<b>errno.h</b>&gt;<b>, provides symbolic names for various error codes.</b></p> <h2>Macro Definition Documentation</h2> <h3>#define EDOM 33</h3>
<p>Domain error.</p> <h3>#define ERANGE 34</h3>
<p>Range error.</p> <h2>Variable Documentation</h2> <h3>int errno [extern]</h3>
<p>Error code for last error encountered by library. The variable errno holds the last error code encountered by a library function. This variable must be cleared by the user prior to calling a library function.</p>

<p><b>Warning</b></p>
<p>The errno global variable is not safe to use in a threaded or multi-task system. A race condition can occur if a task is interrupted between the call which sets error and when the task examines errno. If another task changes errno during this time, the result will be incorrect for the interrupted task.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for AVR-LibC from the source code.</p>
