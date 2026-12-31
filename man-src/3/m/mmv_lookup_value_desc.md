---
title: "mmv_lookup_value_desc(3)"
name: "mmv_lookup_value_desc"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mmv_lookup_value_desc/"
description: "mmv_lookup_value_desc – find a value in the Memory Mapped Value file"
---

<p><b>mmv_lookup_value_desc</b> - find a value in the Memory Mapped Value file</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/mmv_stats.h&gt;</p>
<p>pmAtomValue *mmv_lookup_value_desc(void *<i>addr</i>, <br/> const char *<i>metric</i>, const char *<i>inst</i>); <br/>
</p>
<p>cc ... -lpcp_mmv -lpcp</p> <h2>DESCRIPTION</h2>
<p><b>mmv_lookup_value_desc</b> searches for the value of the instance identified by the external instance name <i>inst</i> of the metric <i>metric</i> in the <b><a href="/docs/linux/man/5-mmv/">MMV</a></b>(5) file. <i>addr</i> is the address returned from <b>mmv_stats_init</b>().</p>
<p>The pointer returned points to a pmAtomValue union, which is defined as follows:</p>

<pre>    typedef union {
        __int32_t   l;      /* 32-bit signed */
        __uint32_t  ul;     /* 32-bit unsigned */
        __int64_t   ll;     /* 64-bit signed */
        __uint64_t  ull;    /* 64-bit unsigned */
        float       f;      /* 32-bit floating point */
        double      d;      /* 64-bit floating point */
        char         *cp;   /* char ptr */
	pmValueBlock *vbp;  /* pmValueBlock ptr */
    } pmAtomValue;</pre>
<p>MMV string values should be set using either of the <b>mmv_set_string</b> or <b>mmv_set_strlen</b> routines.</p> <h2>RETURNS</h2>
<p>The function returns the address inside of the memory mapped region on success or NULL on failure.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-mmv_stats_init/">mmv_stats_init</a></b>(3), <b><a href="/docs/linux/man/3-mmv_inc_value/">mmv_inc_value</a></b>(3) and <b><a href="/docs/linux/man/5-mmv/">mmv</a></b>(5).</p>
