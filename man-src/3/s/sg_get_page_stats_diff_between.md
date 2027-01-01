---
title: "sg_get_page_stats_diff_between(3)"
name: "sg_get_page_stats_diff_between"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sg_get_page_stats_diff_between/"
description: "sg_get_page_stats, sg_get_page_stats_r, sg_get_page_stats_diff, sg_get_page_stats_diff_between, sg_free_page_stats – get paging statistics"
---

<p>sg_get_page_stats, sg_get_page_stats_r, sg_get_page_stats_diff, sg_get_page_stats_diff_between, sg_free_page_stats – get paging statistics</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;statgrab.h&gt;
sg_page_stats *sg_get_page_stats
(size_t *entries);
sg_page_stats *sg_get_page_stats_r
(size_t *entries);
sg_page_stats *sg_get_page_stats_diff
(size_t *entries);
sg_page_stats *sg_get_page_stats_diff_between
(const sg_page_stats *cur, const sg_page_stats *last, size_t *entries);
sg_error sg_free_page_stats
(sg_page_stats *data);</code></pre><h2>DESCRIPTION</h2>
<p>The page stats module deliver the number of pages swapped in and out, either since the machine has been booted (by the <b>sg_get_page_stats</b>() and <b>sg_get_page_stats_r</b>() functions) or the difference between two measured statistics (by the <b>sg_get_page_stats_diff</b>() and <b>sg_get_page_stats_diff_between</b>() functions).</p>
<p>The <b>sg_get_page_stats_diff</b>() function calculates the difference between the last call to the function <b>sg_get_page_stats</b>() in this thread (the statistics of the earlier call are saved and <b>sg_get_page_stats</b>() is called immediately after this).</p>
<p><b>API Shortcut</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="border-right-style: solid;">function</td> <td style="border-right-style: solid;">returns</td> <td>data owner</td> </tr> <tr> <td style="border-right-style: solid;">sg_get_page_stats</td> <td style="border-right-style: solid;">sg_page_stats *</td> <td>libstatgrab (thread local)</td> </tr> <tr> <td style="border-right-style: solid;">sg_get_page_stats_r</td> <td style="border-right-style: solid;">sg_page_stats *</td> <td>caller</td> </tr> <tr> <td style="border-right-style: solid;">sg_get_page_stats_diff</td> <td style="border-right-style: solid;">sg_page_stats *</td> <td>libstatgrab (thread local)</td> </tr> <tr> <td style="border-right-style: solid;">sg_get_page_stats_diff_between</td> <td style="border-right-style: solid;">sg_page_stats *</td> <td>caller</td> </tr>
</table>
<p>The sg_page_stats buffer received from <b>sg_get_page_stats_r</b>() and the <b>sg_get_page_stats_diff_between</b>() must be freed using <b>sg_free_page_stats</b>() when not needed any more. The caller is responsible for doing it.</p> <h2>RETURN VALUES</h2>
<pre>typedef struct{
        unsigned long long pages_pagein;
        unsigned long long pages_pageout;
        time_t systime;
}sg_page_stats;
    </pre>
<dl> 
<dt>pages_pagein</dt> 
<dd>The number of pages swapped into memory.</dd> 
<dt>pages_pageout</dt> 
<dd>The number of pages swapped out of memory (to swap).</dd> 
<dt>systime</dt> 
<dd>The timestamp when the above stats where collected in seconds since epoch or the time period over which pages_pagein and pages_pageout were transferred.</dd>
</dl> <h2>BUGS</h2>
<p>Solaris doesn't seem to report accurately. It reports the number of pages swapped into memory, not necessarily from swap. This feature isn't deemed entirely reliable.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-statgrab/">statgrab</a></b>(3)</p> <h2>WEBSITE</h2>
<p>⟨https://libstatgrab.org/⟩</p>
