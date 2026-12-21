---
title: "__ppc_mdoom(3)"
name: "__ppc_mdoom"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__ppc_mdoom/"
description: "__ppc_yield, __ppc_mdoio, __ppc_mdoom – Hint the processor to release shared resources"
---

<p>__ppc_yield, __ppc_mdoio, __ppc_mdoom – Hint the processor to release shared resources</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/platform/ppc.h&gt;
void __ppc_yield(void);
void __ppc_mdoio(void);
void __ppc_mdoom(void);</code></pre><h2>DESCRIPTION</h2>
<p>These functions provide hints about the usage of resources that are shared with other processors on the Power architecture. They can be used, for example, if a program waiting on a lock intends to divert the shared resources to be used by other processors.</p>
<p><b>__ppc_yield</b>() provides a hint that performance will probably be improved if shared resources dedicated to the executing processor are released for use by other processors.</p>
<p><b>__ppc_mdoio</b>() provides a hint that performance will probably be improved if shared resources dedicated to the executing processor are released until all outstanding storage accesses to caching-inhibited storage have been completed.</p>
<p><b>__ppc_mdoom</b>() provides a hint that performance will probably be improved if shared resources dedicated to the executing processor are released until all outstanding storage accesses to cacheable storage for which the data is not in the cache have been completed.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>__ppc_yield (), __ppc_mdoio (), __ppc_mdoom ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>HISTORY</h2>
<p>glibc 2.18.</p> <h2>SEE ALSO</h2>
<p><b>__ppc_set_ppr_med</b>(3)</p>
<p><i>Power ISA, Book II - Section 3.2 (&quot;or&quot; architecture)</i></p>
