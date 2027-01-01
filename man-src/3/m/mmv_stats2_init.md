---
title: "mmv_stats2_init(3)"
name: "mmv_stats2_init"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mmv_stats2_init/"
description: "mmv_stats_init, mmv_stats2_init – create and initialize Memory Mapped Value file"
---

<p><b>mmv_stats_init</b>, <b>mmv_stats2_init</b> - create and initialize Memory Mapped Value file</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/mmv_stats.h&gt;</p>
<p>void *mmv_stats_init(const char *<i>name</i>, <br/> int <i>cluster</i>, mmv_stats_flags_t <i>flags</i>, const mmv_metric_t *<i>stats</i>, int <i>nstats</i>, mmv_indom_t *<i>indoms</i>, int <i>nindoms</i>); <br/> <br/> void *mmv_stats2_init(const char *<i>name</i>, <br/> int <i>cluster</i>, mmv_stats_flags_t <i>flags</i>, const mmv_metric2_t *<i>stats2</i>, int <i>nstats2</i>, mmv_indom2_t *<i>indoms2</i>, int <i>nindoms2</i>); <br/>
</p>
<p>cc ... -lpcp_mmv -lpcp</p> <h2>DESCRIPTION</h2>
<p><b>Note: these functions are deprecated - see mmv_stats_registry(3).</b></p>
<p><b>mmv_stats_init</b> creates and initializes the content of the <i><a href="/docs/linux/man/5-mmv/">MMV</a></i>(5) file, returning a handle that is used in subsequent MMV API calls.</p>
<p><b>mmv_stats2_init</b> is equivalent to <b>mmv_stats_init</b> except that it provides an option for longer metric and instance names.</p>
<p><b>mmv_stats_stop</b> performs an orderly shutdown of the mapping handle returned by an earlier initialization call.</p>
<p>The file is created in the $PCP_TMP_DIR/mmv directory, <i>name</i> argument is expected to be a basename of the file, not the full path. The metadata content of the file does not change after the file has been created.</p>
<p>The old file is removed unconditionally unless there was an error.</p>
<p><i>cluster</i> is the preferred MMV PMDA cluster ID to be used for the metrics originating from this call to <b>mmv_stats_init</b>. The <i>flags</i> provide additional control over the behaviour of the MMV PMDA - e.g. use of MMV_FLAG_PROCESS will ensure values are only exported when the instrumented application is running - this is verified on each request for new values.</p>
<p><i>stats</i> is the array of <b>mmv_metric_t</b> elements of length <i>nstats</i>. Each element of the array describes one PCP metric.</p>

<pre>        typedef struct {
            char name[MMV_NAMEMAX];     /* Name of the metric */
            __uint32_t item;            /* Item component of PMID */
            mmv_metric_type_t type;     /* Type of the metric */
            mmv_metric_sem_t semantics; /* Semantics of the metric */
            pmUnits dimension;          /* Dimensions (TIME,SPACE,etc) */
            __uint32_t indom;           /* Instance domain identifier */
            char *shorttext;            /* Optional, one-line help */
            char *helptext;             /* Optional, full help text */
        } mmv_metric_t;</pre>
<p><i>stats2</i> is the array of <b>mmv_metric2_t</b> elements of length <i>nstats2</i>. Each element of the array describes one PCP metric, the only difference to <i>stats</i> is the lifting of the restriction on name length (previously MMV_NAMEMAX, which is 64 bytes).</p>

<pre>        typedef struct {
            char *name;                 /* Name of the metric */
            __uint32_t item;            /* Item component of PMID */
            mmv_metric_type_t type;     /* Type of the metric */
            mmv_metric_sem_t semantics; /* Semantics of the metric */
            pmUnits dimension;          /* Dimensions (TIME,SPACE,etc) */
            __uint32_t indom;           /* Instance domain identifier */
            char *shorttext;            /* Optional, one-line help */
            char *helptext;             /* Optional, full help text */
        } mmv_metric2_t;</pre>
<p>If <b>indom</b> is not zero and not PM_INDOM_NULL, then the metric has multiple values and there must be a corresponding <i>indom</i> entry in the <i>indom</i> list (uniquely identified by <b>serial</b> number).</p>
<p>The <i>stats</i> and <i>stats2</i> arrays cannot contain any elements which have no name - this is considered an error and no metrics will be exported in this case.</p>
<p><i>indoms</i> is the array of <b>mmv_indom_t</b> elements of length <i>nindoms</i>. Each element of the array describes one PCP instance domain.</p>

<pre>        typedef struct {
            __int32_t internal;
            char external[MMV_NAMEMAX];
        } mmv_instances_t;
        typedef struct {
            __uint32_t serial;           /* Unique serial number */
            __uint32_t count;            /* Number of instances */
            mmv_instances_t *instances;  /* Internal/external IDs */
            char *shorttext;             /* Short help text */
            char *helptext;              /* Long help text */
        } mmv_indom_t;</pre>
<p><i>indoms2</i> is the array of <b>mmv_indom2_t</b> elements of length <i>nindoms2</i>. Each element of the array describes one PCP instance domain, and the only difference to <i>indoms</i> is the lifting of the restriction on external instance name lengths (previously MMV_NAMEMAX, which is 64 bytes).</p>

<pre>        typedef struct {
            __int32_t internal;
            char *external;
        } mmv_instances2_t;
        typedef struct {
            __uint32_t serial;           /* Unique serial number */
            __uint32_t count;            /* Number of instances */
            mmv_instances2_t *instances; /* Internal/external IDs */
            char *shorttext;             /* Short help text */
            char *helptext;              /* Long help text */
        } mmv_indom2_t;</pre> <h2>RETURN VALUES</h2>
<p>These functions return the address of the memory mapped region on success. On failure, NULL is returned and <i>errno</i> is set to a value suitable for decoding with <b><a href="/docs/linux/man/3-strerror/">strerror</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b>mmv_stats_registry</b>(3), <b><a href="/docs/linux/man/3-mmv_lookup_value_desc/">mmv_lookup_value_desc</a></b>(3), <b><a href="/docs/linux/man/3-mmv_inc_value/">mmv_inc_value</a></b>(3), <b><a href="/docs/linux/man/3-strerror/">strerror</a></b>(3) and <b><a href="/docs/linux/man/5-mmv/">mmv</a></b>(5).</p>
