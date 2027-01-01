---
title: "mmv_stats_registry(3)"
name: "mmv_stats_registry"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mmv_stats_registry/"
description: "mmv_stats_registry, mmv_stats_start, mmv_stats_stop – Initialize the Memory Mapped Value file"
---

<p><b>mmv_stats_registry</b>, <b>mmv_stats_start</b>, <b>mmv_stats_stop</b> - Initialize the Memory Mapped Value file</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/mmv_stats.h&gt;</p>
<p>mmv_registry_t *mmv_stats_registry(const char *<i>file</i>, <br/> int <i>cluster</i>, mmv_stats_flags_t <i>flags</i>); <br/> <br/> void *mmv_stats_start(mmv_registry_t *<i>registry</i>); <br/> void mmv_stats_stop(const char *<i>fname</i>, <br/> void *<i>addr</i>); <br/>
</p>
<p>cc ... -lpcp_mmv -lpcp</p> <h2>DESCRIPTION</h2>
<p><b>mmv_stats_registry</b> initializes an opaque structure that defines various aspects of a memory mapped file. This file is used for lightweight interprocess communication between an instrumented application and <i><a href="/docs/linux/man/1-pmdammv/">pmdammv</a></i>(1).</p>
<p>The <b>mmv_stats_registry</b> interface is used to allocate a registry, and allows the <i>name</i> of the <i><a href="/docs/linux/man/5-mmv/">MMV</a></i>(5) file, the <i>cluster</i> identifier and the <i>flags</i> (if any) to be set. It returns a handle that is used in subsequent MMV API calls when adding metrics, indoms, instances and labels to the registry - before actually creating the file.</p>
<p><b>mmv_stats_start</b> is the call that creates the <i><a href="/docs/linux/man/5-mmv/">MMV</a></i>(5) file with the handle that returns <b>mmv_stats_registry</b>. It returns the mapped memory handle used in subsequent MMV API calls, such as <b><a href="/docs/linux/man/3-mmv_inc_value/">mmv_inc_value</a></b>(3).</p>
<p><b>mmv_stats_stop</b> performs an orderly shutdown of the mapping handle returned by an earlier initialization call and also frees the registry structure.</p>
<p>The combination of <b>mmv_stats_registry</b> and <b>mmv_stats_start</b> do the same as the deprecated calls <b>mmv_stats2_init</b>. However, now, one should first call <b>mmv_stats_registry</b> and then the API calls that add instances, indoms, metrics and labels. In this way, there is no need to know in advance which version of the MMV(1|2|3) mapping will be used as it is calculated automatically.</p>
<p>The file is created in the <i>$PCP_TMP_DIR/mmv</i> directory, the <i>name</i> argument is expected to be a basename of the file, not the full path. The metadata content of the file does not change after the file has been created.</p>
<p>The old file is removed unconditionally unless there was an error.</p>
<p><i>cluster</i> is the preferred MMV PMDA cluster ID to be used for the metrics the originates the call <b>mmv_stats_start</b>. The <i>flags</i> provide additional control over the behaviour of the MMV PMDA - e.g. use of MMV_FLAG_PROCESS will ensure values are only exported when the instrumented application is running - this is verified on each request for new values.</p>
<p>The next sections explain how to add metrics, indoms, instances and labels.</p> <h2>ADD METRICS</h2>
<p><b>int mmv_stats_add_metric(mmv_registry_t *registry,</b> <br/> const char *<i>name</i>, int <i>item</i>, mmv_metric_type_t <i>type</i>, mmv_metric_sem_t <i>sem</i>, pmUnits <i>units</i>, int <i>serial</i>, const char *<i>shorthelp</i>, const char *<i>longhelp</i>); <br/>
</p>
<p>When adding a metric, internally it is being handled using the next struct. <i>sem</i> match in the struct is semantics. <i>units</i> match in the struct is dimension. <i>serial</i> match in the struct is indom.</p>

<pre>        typedef struct {
            char *name;                 /* Name of the metric */
            __uint32_t item;            /* Item component of PMID */
            mmv_metric_type_t type;     /* Type of the metric */
            mmv_metric_sem_t semantics; /* Semantics of the metric */
            pmUnits dimension;          /* Dimensions (TIME,SPACE,etc) */
            __uint32_t indom;           /* Instance domain identifier */
            char *shorttext;            /* Optional, one-line help */
            char *helptext;             /* Optional, full help text */
        } mmv_metric2_t;</pre> <h2>ADD INDOMS</h2>
<p><b>int mmv_stats_add_indom(mmv_registry_t *</b><i>registry</i><b>,</b> <br/> int <i>serial</i>, const char *<i>shorthelp</i>, const char *<i>longhelp</i>); <br/>
</p>
<p>When adding an indom, internally it is being handled using the next struct.</p>

<pre>        typedef struct {
            __uint32_t serial;           /* Unique serial number */
            __uint32_t count;            /* Number of instances */
            mmv_instances2_t *instances; /* Internal/external IDs */
            char *shorttext;             /* Short help text */
            char *helptext;              /* Long help text */
        } mmv_indom2_t;</pre>
 <h2>ADD INSTANCES</h2>
<p><b>int mmv_stats_add_instance(mmv_registry_t *</b><i>registry</i><b>,</b> <br/> int <i>serial</i>, int <i>instid</i>, const char *<i>instname</i>); <br/>
</p>
<p>When adding an instance, internally it is being handled using the next struct. <i>instid</i> match in the struct is internal while <i>instname</i> is external.</p>

<pre>        typedef struct {
            __int32_t internal;
            char *external;
        } mmv_instances2_t;
</pre>
<p>It is worth mentioning that if the indom of the instance is not found it returns an error.</p> <h2>ADD LABELS</h2>
<p><b>int mmv_stats_add_registry_label(mmv_registry_t *</b><i>registry</i><b>,</b> <br/> const char *<i>name</i>, const char *<i>value</i>, mmv_value_type_t <i>type</i>, int <i>optional</i>); <br/>
</p>
<p>int mmv_stats_add_indom_label(mmv_registry_t *<i>registry</i>, <br/> int <i>serial</i>, const char *<i>name</i>, const char *<i>value</i>, mmv_value_type_t <i>type</i>, int <i>optional</i>); <br/>
</p>
<p>int mmv_stats_add_metric_label(mmv_registry_t *<i>registry</i>, <br/> int <i>item</i>, const char *<i>name</i>, const char *<i>value</i>, mmv_value_type_t <i>type</i>, int <i>optional</i>); <br/>
</p>
<p>int mmv_stats_add_instance_label(mmv_registry_t *<i>registry</i>, <br/> int <i>serial</i>, int <i>instid</i>, const char *<i>name</i>, const char *<i>value</i>, mmv_value_type_t <i>type</i>, int <i>optional</i>); <br/>
</p>
<p><i>registry</i> is the handle obtained from <b>mmv_stats_registry</b>. <i>name</i> and <i>value</i> are the strings that will form the label.</p>
<p><i>type</i> specifies the value type that can be: MMV_STRING_TYPE, MMV_NUMBER_TYPE, MMV_BOOLEAN_TYPE, MMV_NULL_TYPE, MMV_ARRAY_TYPE and MMV_MAP_TYPE.</p>
<p>At the moment there is a simple check of the correctness of the value. After adding a label, it is called a function to verify if it is correct.</p>
<p>Additionally, if <i>optional</i> is set, it is added the flag PM_LABEL_OPTIONAL.</p>
<p><i>serial</i> is the serial of the indom when adding an indom or instance label. <i>item</i> is the metric identifier when adding a metric label. Finally, when adding a registry label it is not necessary to give the cluster id because it will be taken from the internal registry struct already created.</p>
<p><b>mmv_stats_add_registry_label</b> adds a PM_LABEL_CLUSTER.</p>
<p><b>mmv_stats_add_indom_label</b> adds a PM_LABEL_INDOM.</p>
<p><b>mmv_stats_add_metric_label</b> adds a PM_LABEL_ITEM.</p>
<p><b>mmv_stats_add_instance_label</b> adds a PM_LABEL_INSTANCES.</p> <h2>RETURN VALUES</h2><p> When adding metrics, indoms, instances and labels, if correct returns 0 <br/> and if not it returns an errno code. The other functions return the address <br/> of the memory mapped region on success. On failure, NULL is returned and <br/> <i>errno</i> is set to a value suitable for decoding with <b><a href="/docs/linux/man/3-strerror/">strerror</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-mmv_inc_value/">mmv_inc_value</a></b>(3), <b><a href="/docs/linux/man/3-mmv_lookup_value_desc/">mmv_lookup_value_desc</a></b>(3), <b><a href="/docs/linux/man/3-strerror/">strerror</a></b>(3) and <b><a href="/docs/linux/man/5-mmv/">mmv</a></b>(5).</p>
