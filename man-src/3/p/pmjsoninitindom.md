---
title: "pmjsonInitIndom(3)"
name: "pmjsoninitindom"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmjsoninitindom/"
description: "pmjsonGet, pmjsonPrint, pmjsonInit, pmjsonInitIndom – JSON string helpers and metrics extraction"
---

<p><b>pmjsonGet</b>, <b>pmjsonPrint</b>, <b>pmjsonInit</b>, <b>pmjsonInitIndom</b> - JSON string helpers and metrics extraction</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/pmjson.h&gt;</p>
<p>typedef int (*json_get)(void *<i>buffer</i>, <br/> int <i>length</i>, void *<i>data</i>); <br/> <br/> int pmjsonGet(json_metric_desc *<i>json_metrics</i>, <br/> int <i>nmetrics</i>, pmInDom <i>indom</i>, json_get <i>callback</i>, void *<i>data</i>); <br/> <br/> int pmjsonPrint(FILE *<i>fp</i>, <br/> json_flag *<i>output_flags</i>, const char *<i>json_pointer</i>, json_get <i>callback</i>, void *<i>data</i>); <br/>
</p>
<p>int pmjsonInit(int <i>fd</i>, <br/> json_metric_desc *<i>json_metrics</i>, int <i>nmetrics</i>); <br/> <br/> int pmjsonInitIndom(int <i>fd</i>, <br/> json_metric_desc *<i>json_metrics</i>, int <i>nmetrics</i>, pmInDom <i>indom</i>); <br/>
</p>
<p>cc ... -lpcp_web</p> <h2>DESCRIPTION</h2>
<p><b>pmjsonGet</b> performs metric value extraction from JSON strings for a Performance Metric Domain Agent (<b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3)). Metrics and instances are defined by the <i>json_metrics</i> parameter. The result of parsing is the extraction of values for the requested metrics (as defined in the <i>json_pointer</i> field) in the values field.</p>
<p>A simple diagnostic utility for reporting JSON strings is provided as a convenience as well. Its <i>output_flags</i> argument allows it to support a variety of alternate output formats, including minimal JSON (no optional whitespace), pretty-printed, and a simple YAML subset.</p>
<p><i>json_metrics</i> is the array of json_metric_desc struct which contains the json pointer to the metric data, possible flags to check the data against, number of values (in the case of an array), <i>pmAtomValue</i> where the data is stored, as well as the instance domain in the event the PMDA has multiple instance domains. The number of elements in the <i>json_metrics</i> array is indicated by the <i>nmetrics</i> parameter.</p>
<p>Interfaces for common cases are provided - <b>pmjsonInit</b> specifies a call to the JSON parsing and metric value extraction functionality where there are no instance domains (or the PMDA wishes to perform instance domain operations itself) and where data can be read directly from an open file descriptor. <b>pmjsonInitIndom</b> is similar, but makes use of the <b><a href="/docs/linux/man/3-pmdacachestore/">pmdaCacheStore</a></b>(3) function where possible.</p>
<p>The JSON string must be provided by the <i>callback</i> function. This function is passed a memory <i>buffer</i> of <i>length</i> bytes and an opaque user <i>data</i> pointer which is unchanged from the original call to <b>pmjsonGet</b> or <b>pmjsonPrint</b>. The returned result must be the number of bytes written into <i>buffer</i>, zero when no more data is available or less than zero on error conditions.</p>
<p><i>indom</i> is the instance domain to be passed to <b>pmdaCacheStore</b>.</p>

<pre>	typedef struct json_metrics_desc {
	    char          *json_pointer;  /* json pointer to metric */
	    int           flags;          /* flags to check if set */
	    int           num_values;     /* number of values */
	    pmAtomValue   values;         /* metric value */
	    char          *dom;           /* instance domain */
	} json_metric_desc;</pre>
<p>The JSON Pointer syntax current follows <i>RFC6901</i> in specifying a metrics location within the JSON document.</p> <h2>EXAMPLE</h2>
<p>For the sample JSON document:</p>

<pre>{
    &quot;Name&quot;: &quot;/clever_almeida&quot;,
    &quot;State&quot;: {
        &quot;Dead&quot;: false,
        &quot;Error&quot;: &quot;&quot;,
        &quot;ExitCode&quot;: 0,
        &quot;FinishedAt&quot;: &quot;2016-07-18T21:21:20.332488706Z&quot;,
        &quot;OOMKilled&quot;: false,
        &quot;Paused&quot;: false,
        &quot;Pid&quot;: 0,
        &quot;Restarting&quot;: false,
        &quot;Running&quot;: false,
        &quot;StartedAt&quot;: &quot;2016-07-18T14:10:58.52487316Z&quot;
    }
}</pre>
<p>A possible corresponding json_metric array would be as follows for the Pid, Name, and metrics to indicate whether the container is Running, Paused, or Restarting.</p>

<pre>static json_metric_desc json_metrics[] = {
    { &quot;State/Pid&quot;, 0, 1, {0}, &quot;&quot;},
    { &quot;Name&quot;, 0, 1, {0}, &quot;&quot;},
    { &quot;State/Running&quot;, CONTAINER_FLAG_RUNNING, 1, {0}, &quot;&quot;},
    { &quot;State/Paused&quot;, CONTAINER_FLAG_PAUSED, 1, {0}, &quot;&quot;},
    { &quot;State/Restarting&quot;, CONTAINER_FLAG_RESTARTING, 1, {0}, &quot;&quot;},
};</pre> <h2>RETURN CODE</h2>
<p>The functions return zero on success, otherwise an error code suitable for passing to <b><a href="/docs/linux/man/3-pmerrstr_r/">pmErrStr_r</a></b>(3) is returned.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3), <b><a href="/docs/linux/man/3-pmerrstr_r/">pmErrStr_r</a></b>(3), <b><a href="/docs/linux/man/3-pmdacachestore/">pmdaCacheStore</a></b>(3), <b>https://www.json.org/</b>, <b>https://tools.ietf.org/html/rfc7159</b>, and <b>https://tools.ietf.org/html/rfc6901</b>.</p>
