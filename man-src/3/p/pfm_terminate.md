---
title: "pfm_terminate(3)"
name: "pfm_terminate"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pfm_terminate/"
description: "pfm_terminate – free resources used by library"
---

<p>pfm_terminate – free resources used by library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;perfmon/pfmlib.h&gt;
int pfm_terminate(void);</code></pre><h2>DESCRIPTION</h2>
<p>This is the last function that a program <b>must</b> call to free all the resources allocated by the library, e.g., memory. The function is not reentrant, caller must ensure only one thread at a time is executing it.</p>
 <h2>RETURN</h2>
<p>There is no return value to this function</p> <h2>AUTHOR</h2>
<p>Stephane Eranian &lt;eranian@gmail.com&gt;</p>
