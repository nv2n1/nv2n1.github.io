---
title: "__ppc_get_timebase_freq(3)"
name: "__ppc_get_timebase_freq"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__ppc_get_timebase_freq/"
description: "__ppc_get_timebase, __ppc_get_timebase_freq – get the current value of the Time Base Register on Power architecture and its frequency."
---

<p>__ppc_get_timebase, __ppc_get_timebase_freq – get the current value of the Time Base Register on Power architecture and its frequency.</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/platform/ppc.h&gt;
uint64_t __ppc_get_timebase(void);
uint64_t __ppc_get_timebase_freq(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>__ppc_get_timebase</b>() reads the current value of the Time Base Register and returns its value, while <b>__ppc_get_timebase_freq</b>() returns the frequency in which the Time Base Register is updated.</p>
<p>The Time Base Register is a 64-bit register provided by Power Architecture processors. It stores a monotonically incremented value that is updated at a system-dependent frequency that may be different from the processor frequency.</p> <h2>RETURN VALUE</h2>
<p><b>__ppc_get_timebase</b>() returns a 64-bit unsigned integer that represents the current value of the Time Base Register.</p>
<p><b>__ppc_get_timebase_freq</b>() returns a 64-bit unsigned integer that represents the frequency at which the Time Base Register is updated.</p> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>__ppc_get_timebase</b>()</dt> 
<dd>glibc 2.16.</dd> 
<dt><b>__ppc_get_timebase_freq</b>()</dt> 
<dd>glibc 2.17.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following program will calculate the time, in microseconds, spent between two calls to <b>__ppc_get_timebase</b>().</p> <h3>Program source</h3>

<pre>#include &lt;inttypes.h&gt;
#include &lt;stdint.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;sys/platform/ppc.h&gt;
/* Maximum value of the Time Base Register: 2^60 - 1.
   Source: POWER ISA.  */
#define MAX_TB 0xFFFFFFFFFFFFFFF
int
main(void)
{
    uint64_t tb1, tb2, diff;
    uint64_t freq;
    freq = __ppc_get_timebase_freq();
    printf(&quot;Time Base frequency = %w64u Hz\n&quot;, freq);
    tb1 = __ppc_get_timebase();
    // Do some stuff...
    tb2 = __ppc_get_timebase();
    if (tb2 &gt; tb1) {
        diff = tb2 - tb1;
    } else {
        /* Treat Time Base Register overflow.  */
        diff = (MAX_TB - tb2) + tb1;
    }
    printf(&quot;Elapsed time  = %1.2f usecs\n&quot;,
           (double) diff * 1000000 / freq);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-time/">time</a></b>(2), <b><a href="/docs/linux/man/3-usleep/">usleep</a></b>(3)</p>
