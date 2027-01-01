---
title: "sg_get_cpu_stats_diff_between(3)"
name: "sg_get_cpu_stats_diff_between"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sg_get_cpu_stats_diff_between/"
description: "sg_get_cpu_stats, sg_get_cpu_stats_r, sg_get_cpu_stats_diff, sg_get_cpu_stats_diff_between, sg_get_cpu_percents, sg_get_cpu_percents_of, sg_get_cpu_percents_r, sg_free_cpu_stats – get cpu usage"
---

<p>sg_get_cpu_stats, sg_get_cpu_stats_r, sg_get_cpu_stats_diff, sg_get_cpu_stats_diff_between, sg_get_cpu_percents, sg_get_cpu_percents_of, sg_get_cpu_percents_r, sg_free_cpu_stats – get cpu usage</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;statgrab.h&gt;
sg_cpu_percents *sg_get_cpu_percents
(size_t *entries);
sg_cpu_percents *sg_get_cpu_percents_of
(sg_cpu_percent_source cps, size_t *entries);
sg_cpu_percents *sg_get_cpu_percents_r
(const sg_cpu_stats *whereof, size_t *entries);
void sg_free_cpu_percents
(sg_cpu_percents *data);
sg_cpu_stats *sg_get_cpu_stats
(size_t *entries);
sg_cpu_stats *sg_get_cpu_stats_diff
(size_t *entries);
sg_cpu_stats *sg_get_cpu_stats_r
(size_t *entries);
sg_cpu_stats *sg_get_cpu_stats_diff_between
(const sg_cpu_stats *cpu_now, const sg_cpu_stats *cpu_last, size_t *entries);
sg_error sg_free_cpu_stats
(sg_cpu_stats *data);</code></pre><h2>DESCRIPTION</h2>
<p>These are the categories of data delivered by the cpu stats module: <b>sg_get_cpu_stats</b>() and <b>sg_get_cpu_stats_r</b>() deliver native cpu counters since the machine has been started, <b>sg_get_cpu_stats_diff</b>() and <b>sg_get_cpu_stats_diff_between</b>() deliver native cpu counters between two <b>sg_get_cpu_stats</b>() calls and <b>sg_get_cpu_percents_of</b>() and <b>sg_get_cpu_percents_r</b>() deliver correlated relative cpu counters (where total is 100%).</p>
<p><b>API Shortcut</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="border-right-style: solid;">function</td> <td style="border-right-style: solid;">returns</td> <td>data owner</td> </tr> <tr> <td style="border-right-style: solid;">sg_get_cpu_stats</td> <td style="border-right-style: solid;">sg_cpu_stats *</td> <td>libstatgrab (thread local)</td> </tr> <tr> <td style="border-right-style: solid;">sg_get_cpu_stats_r</td> <td style="border-right-style: solid;">sg_cpu_stats *</td> <td>caller</td> </tr> <tr> <td style="border-right-style: solid;">sg_get_cpu_stats_diff</td> <td style="border-right-style: solid;">sg_cpu_stats *</td> <td>libstatgrab (thread local)</td> </tr> <tr> <td style="border-right-style: solid;">sg_get_cpu_stats_diff_between</td> <td style="border-right-style: solid;">sg_cpu_stats *</td> <td>caller</td> </tr> <tr> <td style="border-right-style: solid;">sg_get_cpu_percents_of</td> <td style="border-right-style: solid;">sg_cpu_percents *</td> <td>libstatgrab (thread local)</td> </tr> <tr> <td style="border-right-style: solid;">sg_get_cpu_percents_r</td> <td style="border-right-style: solid;">sg_cpu_percents *</td> <td>caller</td> </tr>
</table>
<p>The sg_cpu_stats buffer received from <b>sg_get_cpu_stats_r</b>() and the <b>sg_get_cpu_stats_diff_between</b>() as well as the sg_cpu_percents buffer received from <b>sg_get_cpu_percents_r</b>() must be freed using <b>sg_free_cpu_stats</b>() or the <b>sg_free_cpu_percents</b>(), respectively, when not needed any more. The caller is responsible for doing it.</p>
<p>The value stored (the &quot;ticks&quot;) will vary between operating systems. For example Solaris has a total of 100 per second, while Linux has substantially more. Also, different operating systems store different information - you won't find nice cpu on Solaris for example.</p>
<p>Modern systems shall provide information about the clock tick resolution by invoking sysconf(_SC_CLK_TCK).</p> <h2>RETURN VALUES</h2>
<p>There are two structures returned by the CPU statistics functions.</p>

<pre>typedef struct {
        unsigned long long user;
        unsigned long long kernel;
        unsigned long long idle;
        unsigned long long iowait;
        unsigned long long swap;
        unsigned long long nice;
        unsigned long long total;
        unsigned long long context_switches;
        unsigned long long voluntary_context_switches;
        unsigned long long involuntary_context_switches;
        unsigned long long syscalls;
        unsigned long long interrupts;
        unsigned long long soft_interrupts;
        time_t systime;
} sg_cpu_stats;
    </pre>

<pre>typedef struct {
        double user;
        double kernel;
        double idle;
        double iowait;
        double swap;
        double nice;
        time_t time_taken;
} sg_cpu_percents;
    </pre>
<dl> 
<dt>user kernel idle iowait swap nice total</dt> 
<dd>The different CPU states.</dd> 
<dt>context_switches voluntary_context_switches involuntary_context_switches syscalls interrupts soft_interrupts</dt> 
<dd>The different program actions on CPU.</dd> 
<dt>systime time_taken</dt> 
<dd>The time taken in seconds since the last call of the function, or the system time.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-statgrab/">statgrab</a></b>(3)</p> <h2>WEBSITE</h2>
<p>⟨https://libstatgrab.org/⟩</p>
