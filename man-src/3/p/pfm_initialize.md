---
title: "pfm_initialize(3)"
name: "pfm_initialize"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pfm_initialize/"
description: "pfm_initialize – initialize library"
---

<p>pfm_initialize – initialize library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;perfmon/pfmlib.h&gt;
int pfm_initialize(void);</code></pre><h2>DESCRIPTION</h2>
<p>This is the first function that a program <b>must</b> call otherwise the library will not operate. This function probes the underlying hardware looking for valid PMU event tables to activate. Multiple distinct PMU tables may be activated at the same time.</p>
<p>The function must be called only once. If the function is called more than once, it does not execute the initialization multiple times, it simply returns the same value as for the first call. This is <b>not a reentrant function</b>. Only one thread at a time can call the function</p>
 <h2>RETURN</h2>
<p>The function returns whether or not it was successful, i.e., at least one PMU was activated. A return value of <b>PFMLIB_SUCCESS</b> indicates success, otherwise the value is an error code.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>PFMLIB_ERR_NOTSUPP</b></dt> 
<dd>No PMU was activated.</dd>
</dl> <h2>AUTHOR</h2>
<p>Stephane Eranian &lt;eranian@gmail.com&gt;</p>
