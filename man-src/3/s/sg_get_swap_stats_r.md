---
title: "sg_get_swap_stats_r(3)"
name: "sg_get_swap_stats_r"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sg_get_swap_stats_r/"
description: "sg_get_mem_stats, sg_get_mem_stats_r, sg_free_mem_stats, sg_get_swap_stats, sg_get_swap_stats_r, sg_free_swap_stats – get VM statistics"
---

<p>sg_get_mem_stats, sg_get_mem_stats_r, sg_free_mem_stats, sg_get_swap_stats, sg_get_swap_stats_r, sg_free_swap_stats – get VM statistics</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;statgrab.h&gt;
sg_mem_stats *sg_get_mem_stats
(size_t *entries);
sg_mem_stats *sg_get_mem_stats_r
(size_t *entries);
sg_error sg_free_mem_stats
(sg_mem_stats *data);
sg_swap_stats *sg_get_swap_stats
(size_t *entries);
sg_swap_stats *sg_get_swap_stats_r
(size_t *entries);
sg_error sg_free_swap_stats
(sg_swap_stats *data);</code></pre><h2>DESCRIPTION</h2>
<p>Memory statistics are accessed through the <b>sg_get_mem_stats</b>() function and the <b>sg_get_mem_stats_r</b>() function. Both return a pointer to a sg_mem_stats buffer. Note that this statistic doesn't need to map the entire physical memory usage, it represents the real memory usable by the operating system.</p>
<p>Memory statistics are accessed through the <b>sg_get_swap_stats</b>() function and the <b>sg_get_swap_stats_r</b>() function. Both return a pointer to a sg_swap_stats buffer.</p>
<p><b>API Shortcut</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="border-right-style: solid;">function</td> <td style="border-right-style: solid;">returns</td> <td>data owner</td> </tr> <tr> <td style="border-right-style: solid;">sg_get_mem_stats</td> <td style="border-right-style: solid;">sg_mem_stats *</td> <td>libstatgrab (thread local)</td> </tr> <tr> <td style="border-right-style: solid;">sg_get_mem_stats_r</td> <td style="border-right-style: solid;">sg_mem_stats *</td> <td>caller</td> </tr> <tr> <td style="border-right-style: solid;">sg_get_swap_stats</td> <td style="border-right-style: solid;">sg_swap_stats *</td> <td>libstatgrab (thread local)</td> </tr> <tr> <td style="border-right-style: solid;">sg_get_swap_stats_r</td> <td style="border-right-style: solid;">sg_swap_stats *</td> <td>caller</td> </tr>
</table>
<p>The sg_mem_stats buffer received from <b>sg_get_mem_stats_r</b>() and the sg_swap_stats buffer received from <b>sg_get_swap_stats_r</b>() must be freed using <b>sg_free_mem_stats</b>() or the <b>sg_free_swap_stats</b>(), respectively, when not needed any more. The caller is responsible for doing it.</p>
<p>On the FreeBSD operating system elevated privileges are required to access the swap statistics. Making the program setgid kmem should be sufficient. Programs running as root will not have this problem.</p> <h2>RETURN VALUES</h2>
<p>The VM system calls can return a pointer to either a sg_mem_stats or a sg_swap_stats.</p>

<pre>typedef struct{
        unsigned long long total;
        unsigned long long free;
        unsigned long long used;
        unsigned long long cache;
        time_t systime;
} sg_mem_stats;
    </pre>
<dl> 
<dt>total</dt> 
<dd>The total amount of real memory in bytes.</dd> 
<dt>free</dt> 
<dd>The free amount of real memory in bytes.</dd> 
<dt>used</dt> 
<dd>The used amount of real memory in bytes.</dd> 
<dt>cache</dt> 
<dd>The amount of real memory in bytes used for caching.</dd> 
<dt>systime</dt> 
<dd>the timestamp when the above stats where collected in seconds since epoch</dd>
</dl>

<pre>typedef struct {
        unsigned long long total;
        unsigned long long used;
        unsigned long long free;
        time_t systime;
} sg_swap_stats;
    </pre>
<dl> 
<dt>total</dt> 
<dd>The total swap space in bytes.</dd> 
<dt>used</dt> 
<dd>The used swap in bytes.</dd> 
<dt>free</dt> 
<dd>The free swap in bytes.</dd> 
<dt>systime</dt> 
<dd>The timestamp when the above stats where collected in seconds since epoch</dd>
</dl> <h2>TODO</h2>
<p>Add a function to hold open the file descriptor to the kernel memory structures. Doing this would allow the elevated privileges to be dropped early on.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-statgrab/">statgrab</a></b>(3)</p> <h2>WEBSITE</h2>
<p>⟨https://libstatgrab.org/⟩</p>
