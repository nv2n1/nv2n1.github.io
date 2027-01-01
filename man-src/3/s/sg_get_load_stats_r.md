---
title: "sg_get_load_stats_r(3)"
name: "sg_get_load_stats_r"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sg_get_load_stats_r/"
description: "sg_get_load_stats, sg_get_load_stats_r, sg_free_load_stats – get system load"
---

<p>sg_get_load_stats, sg_get_load_stats_r, sg_free_load_stats – get system load</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;statgrab.h&gt;
sg_load_stats *sg_get_load_stats
(size_t *entries);
sg_load_stats *sg_get_load_stats_r
(size_t *entries);
sg_error sg_free_load_stats
(sg_load_stats *data);</code></pre><h2>DESCRIPTION</h2>
<p>These calls returns a pointer to a buffer containing information about cumulated machine load.</p>
<p><b>API Shortcut</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="border-right-style: solid;">function</td> <td style="border-right-style: solid;">returns</td> <td>data owner</td> </tr> <tr> <td style="border-right-style: solid;">sg_get_load_stats</td> <td style="border-right-style: solid;">sg_load_stats *</td> <td>libstatgrab (thread local)</td> </tr> <tr> <td style="border-right-style: solid;">sg_get_load_stats_r</td> <td style="border-right-style: solid;">sg_load_stats *</td> <td>caller</td> </tr>
</table>
<p>The sg_load_stats buffer received from <b>sg_get_load_stats_r</b>() must be freed using <b>sg_free_load_stats</b>() when not needed any more. The caller is responsible for doing it.</p>
<p>On most systems this function is just a wrapper to the <b>getloadavg</b> system call.</p> <h2>RETURN VALUES</h2>
<p>The structure returned is of type sg_load_stats.</p>

<pre>typedef struct{
        double min1;
        double min5;
        double min15;
        time_t systime;
}sg_load_stats;
    </pre>
<dl> 
<dt>min1</dt> 
<dd>The load average over 1 minute.</dd> 
<dt>min5</dt> 
<dd>The load average over 5 minutes.</dd> 
<dt>min15</dt> 
<dd>The load average over 15 minutes.</dd> 
<dt>systime</dt> 
<dd>The timestamp when the above stats where collected in seconds since epoch</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-statgrab/">statgrab</a></b>(3)</p> <h2>WEBSITE</h2>
<p>⟨https://libstatgrab.org/⟩</p>
