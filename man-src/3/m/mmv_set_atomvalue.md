---
title: "mmv_set_atomvalue(3)"
name: "mmv_set_atomvalue"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mmv_set_atomvalue/"
description: "mmv_set, mmv_set_value, mmv_set_atomvalue – set a value in a Memory Mapped Value file"
---

<p><b>mmv_set</b>, <b>mmv_set_value</b>, <b>mmv_set_atomvalue</b> - set a value in a Memory Mapped Value file</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/mmv_stats.h&gt;</p>
<p>void mmv_set(void *<i>addr</i>, pmAtomValue *<i>av</i>, void *<i>val</i>); <br/> void mmv_set_value(void *<i>addr</i>, <br/> pmAtomValue *<i>av</i>, double <i>val</i>); <br/> <br/> void mmv_set_atomvalue(void *<i>addr</i>, <br/> pmAtomValue *<i>av</i>, pmAtomValue *<i>val</i>); <br/>
</p>
<p>cc ... -lpcp_mmv -lpcp</p> <h2>DESCRIPTION</h2>
<p><b>mmv_set</b>, <b>mmv_set_value</b> and <b>mmv_set_atomvalue</b> provide convenient ways of directly setting a value for a metric <i>av</i> previously returned by the <b><a href="/docs/linux/man/3-mmv_lookup_value_desc/">mmv_lookup_value_desc</a></b>(3) interface. <i>addr</i> is the address returned from <b><a href="/docs/linux/man/3-mmv_stats_init/">mmv_stats_init</a></b>(3).</p>
<p>These interfaces are typically used with instantaneous and discrete metrics. Refer to <b><a href="/docs/linux/man/3-mmv_inc_value/">mmv_inc_value</a></b>(3) for a mechanism suited to monotonic increasing counter metrics.</p>
<p>With <b>mmv_set</b> and <b>mmv_set_atomvalue</b> the value provided via the <i>val</i> pointer must match the type of the metric and will be used as the new value of the metric.</p>
<p>In the case of <b>mmv_set</b> and <b>mmv_set_value</b>, the pointer value <i>val</i> is internally cast to match the type of the metric and then used as the value for the metric.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-mmv_inc_value/">mmv_inc_value</a></b>(3), <b><a href="/docs/linux/man/3-mmv_stats_init/">mmv_stats_init</a></b>(3), <b><a href="/docs/linux/man/3-mmv_lookup_value_desc/">mmv_lookup_value_desc</a></b>(3) and <b><a href="/docs/linux/man/5-mmv/">mmv</a></b>(5).</p>
