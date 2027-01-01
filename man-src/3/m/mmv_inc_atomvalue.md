---
title: "mmv_inc_atomvalue(3)"
name: "mmv_inc_atomvalue"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mmv_inc_atomvalue/"
description: "mmv_inc, mmv_inc_value, mmv_inc_atomvalue – update a value in a Memory Mapped Value file"
---

<p><b>mmv_inc</b>, <b>mmv_inc_value</b>, <b>mmv_inc_atomvalue</b> - update a value in a Memory Mapped Value file</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/mmv_stats.h&gt;</p>
<p>void mmv_inc_value(void *<i>addr</i>, pmAtomValue *<i>av</i>, double <i>inc</i>); <br/> void mmv_inc_atomvalue(void *<i>addr</i>, <br/> pmAtomValue *<i>av</i>, pmAtomValue *<i>inc</i>); <br/>
</p>
<p>cc ... -lpcp_mmv -lpcp</p> <h2>DESCRIPTION</h2>
<p><b>mmv_inc_value</b> and <b>mmv_inc_atomvalue</b> provide convenient ways of updating a metric <i>av</i> previously returned by the <b><a href="/docs/linux/man/3-mmv_lookup_value_desc/">mmv_lookup_value_desc</a></b>(3) interface. <i>addr</i> is the address returned from <b><a href="/docs/linux/man/3-mmv_stats_init/">mmv_stats_init</a></b>(3).</p>
<p>These interfaces are most commonly used with counter type metrics. Refer to <b>mmv_set_value</b>(3) for a mechanism suited to instantaneous and discrete metrics.</p>
<p>With <b>mmv_inc_atomvalue</b> the value provided via the <i>inc</i> pointer must match the type of the metric, and will be added to the previous value of the metric.</p>
<p>In the case of <b>mmv_inc_value</b> the value of <i>inc</i> is internally cast to match the type of the metric and then added to the previous value of the metric.</p> <h2>SEE ALSO</h2>
<p><b>mmv_set_value</b>(3), <b><a href="/docs/linux/man/3-mmv_stats_init/">mmv_stats_init</a></b>(3), <b><a href="/docs/linux/man/3-mmv_lookup_value_desc/">mmv_lookup_value_desc</a></b>(3) and <b><a href="/docs/linux/man/5-mmv/">mmv</a></b>(5).</p>
