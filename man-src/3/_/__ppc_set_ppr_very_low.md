---
title: "__ppc_set_ppr_very_low(3)"
name: "__ppc_set_ppr_very_low"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__ppc_set_ppr_very_low/"
description: "__ppc_set_ppr_med, __ppc_set_ppr_very_low, __ppc_set_ppr_low, __ppc_set_ppr_med_low, __ppc_set_ppr_med_high – Set the Program Priority Register"
---

<p>Programmer's Manual&quot;</p><h2>NAME</h2>
<p>__ppc_set_ppr_med, __ppc_set_ppr_very_low, __ppc_set_ppr_low, __ppc_set_ppr_med_low, __ppc_set_ppr_med_high - Set the Program Priority Register</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/platform/ppc.h&gt;
void __ppc_set_ppr_med(void);
void __ppc_set_ppr_very_low(void);
void __ppc_set_ppr_low(void);
void __ppc_set_ppr_med_low(void);
void __ppc_set_ppr_med_high(void);</code></pre><h2>DESCRIPTION</h2>
<p>These functions provide access to the <i>Program Priority Register</i> (PPR) on the Power architecture.</p>
<p>The PPR is a 64-bit register that controls the program's priority. By adjusting the PPR value the programmer may improve system throughput by causing system resources to be used more efficiently, especially in contention situations. The available unprivileged states are covered by the following functions:</p>
<dl> 
<dt><b>__ppc_set_ppr_med</b>()</dt> 
<dd>sets the Program Priority Register value to <i>medium</i> (default).</dd> 
<dt><b>__ppc_set_ppr_very_low</b>()</dt> 
<dd>sets the Program Priority Register value to <i>very low</i>.</dd> 
<dt><b>__ppc_set_ppr_low</b>()</dt> 
<dd>sets the Program Priority Register value to <i>low</i>.</dd> 
<dt><b>__ppc_set_ppr_med_low</b>()</dt> 
<dd>sets the Program Priority Register value to <i>medium low</i>.</dd>
</dl>
<p>The privileged state <i>medium high</i> may also be set during certain time intervals by problem-state (unprivileged) programs, with the following function:</p>
<dl> 
<dt><b>__ppc_set_ppr_med_high</b>()</dt> 
<dd>sets the Program Priority to <i>medium high</i>.</dd>
</dl>
<p>If the program priority is medium high when the time interval expires or if an attempt is made to set the priority to medium high when it is not allowed, the priority is set to medium.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>__ppc_set_ppr_med (), __ppc_set_ppr_very_low (), __ppc_set_ppr_low (), __ppc_set_ppr_med_low (), __ppc_set_ppr_med_high ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>__ppc_set_ppr_med</b>()</dt> 
 
<dt><b>__ppc_set_ppr_low</b>()</dt> 
 
<dt><b>__ppc_set_ppr_med_low</b>()</dt> 
<dd>glibc 2.18.</dd> 
<dt><b>__ppc_set_ppr_very_low</b>()</dt> 
 
<dt><b>__ppc_set_ppr_med_high</b>()</dt> 
<dd>glibc 2.23.</dd>
</dl> <h2>NOTES</h2>
<p>The functions <b>__ppc_set_ppr_very_low</b>() and <b>__ppc_set_ppr_med_high</b>() will be defined by <i>&lt;sys/platform/ppc.h&gt;</i> if <b>_ARCH_PWR8</b> is defined. Availability of these functions can be tested using <b>#ifdef _ARCH_PWR8</b>.</p> <h2>SEE ALSO</h2>
<p><b>__ppc_yield</b>(3)</p>
<p><i>Power ISA, Book II - Section 3.1 (Program Priority Registers)</i></p>
