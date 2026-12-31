---
title: "pmwebapi(3)"
name: "pmwebapi"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmwebapi/"
description: "PMWEBAPI – introduction to the Performance Metrics Web Application Programming Interface"
---

<p><b>PMWEBAPI</b> - introduction to the Performance Metrics Web Application Programming Interface</p> <h2>HTTP SYNOPSIS</h2>
<p><b>GET /metrics</b> <br/> GET /series/... <br/> GET /search/... <br/> GET /pmapi/... <br/> POST /logger/...</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmwebapi.h&gt;</b></p>
<p> ... assorted routines ...</p>
<p>cc ... -lpcp_web -lpcp</p> <h2>DESCRIPTION</h2>
<p>The PMWEBAPI is a collection of interfaces providing Performance Co-Pilot services for web applications. It consists of APIs for web applications querying and analysing both live and historical performance data, as well as APIs used by web servers.</p>
<p>The usual HTTP URL-encoded optional parameter rules apply and PMWEBAPI REST requests always follow the convention:</p>
<p><i>/api/endpoint</i>?<i>parameter1</i>=<i>value1</i>&amp;<i>parameter2</i>=<i>value2</i></p>
<p>Examples in all following sections use the <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1) command line utility with a local <b><a href="/docs/linux/man/1-pmproxy/">pmproxy</a></b>(1) server listening on port 44322 (default port). The <b>pmjson</b>(1) utility is used to neatly format any JSON output, as opposed to the compact (minimal whitespace) form provided by default. The examples in the scalable time series section use historical data recorded by the <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) service, in conjunction with a local key-value server.</p> <h2>OPEN METRICS AND OPEN TELEMETRY</h2>
<p>Exporting of live performance metrics in either Open Metrics (<i>https://openmetrics.io</i>) or Open Telemetry (<i>https://opentelemetry.io</i>) formats is available.</p>
<p>All requests are performed on the web server host by default, unless a <i>hostspec</i> parameter is provided.</p> <h3>GET /metrics</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;">Parameters</td> <td style="text-align: center; border-right-style: solid;">Type</td> <td style="text-align: center;">Explanation</td> </tr> <tr> <td style="border-right-style: solid;">names</td> <td style="border-right-style: solid;">string</td> <td>Comma-separated list of metric names</td> </tr> <tr> <td style="border-right-style: solid;">filter</td> <td style="border-right-style: solid;">string</td> <td>Comma-separated list of excluded metric names</td> </tr> <tr> <td style="border-right-style: solid;">match</td> <td style="border-right-style: solid;">string</td> <td>Pattern matching style (exact, glob or regex)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">times</td> <td style="border-right-style: solid;">boolean</td> <td>Append sample times (milliseconds since epoch)</td> </tr> <tr> <td style="border-right-style: solid;">hostspec</td> <td style="border-right-style: solid;">string</td> <td>Host specification as described in <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1)</td> </tr>
</table>
<p>Fetches current values and metadata for all metrics, or only metrics indicated by a comma-separated list of <i>names</i>.</p>
<p>For all numeric metrics with the given NAME prefixes, create an open text export format giving their current value and related metadata.</p>
<p>Choice of output format is selected using the HTTP <i>Accept</i> header. With no header, the default response format is Open Metrics <i>text</i>. Using the header with value <i>application/json</i> switches the response to the Open Telemetry JSON format.</p>
<p>In Open Telemetry response mode, sample timestamps are always included and are reported using nanosecond precision.</p>
 <pre>$ curl -H Accept:application/json -s http://localhost:44322/metrics?names=disk.dev,filesys | pmjson
{
    &quot;resourceMetrics&quot;: [
        {
            &quot;resource&quot;: {
                &quot;attributes&quot;: [ ... ]
            },
            &quot;scopeMetrics&quot;: [
                {
                    &quot;scope&quot;: { ... },
                    &quot;metrics&quot;: [
                        {
                            &quot;name&quot;: &quot;disk.dev.total.bytes&quot;,
                            &quot;description&quot;: &quot;per-disk count of total bytes read and written&quot;,
                            &quot;unit&quot;: &quot;KiBy&quot;,
                            &quot;sum&quot;: {
                                &quot;aggregationTemporality&quot;: &quot;CUMULATIVE&quot;,
                                &quot;isMonotonic&quot;: true,
                                &quot;dataPoints&quot;: [
                                    {
                                        &quot;attributes&quot;: [ ... ]
                                        &quot;timeUnixNano&quot;: &quot;1753934255798173&quot;,
                                        &quot;asInt&quot;: &quot;68927569&quot;
                                    }
                                ]
                            }
                        },
                        ...</pre> <p>In Open Metrics response mode, the native PCP metric metadata (metric name, type, indom, semantics and units) is first output for each metric with <b># PCP</b> prefix. The metadata reported is of the form described on <b><a href="/docs/linux/man/3-pmtypestr/">pmTypeStr</a></b>(3), <b><a href="/docs/linux/man/3-pmindomstr/">pmInDomStr</a></b>(3), <b>pmSemStr</b>(3) and <b><a href="/docs/linux/man/3-pmunitsstr/">pmUnitsStr</a></b>(3) respectively. If the <b><a href="/docs/linux/man/3-pmunitsstr/">pmUnitsStr</a></b>(3) units string is empty, then <b>none</b> is output. The units metadata string may contain spaces and extends to the end of the line.</p>
<p>PCP metric names are mapped so that the <b>.</b> separators are exchanged with <b>_</b> (':' in back-compatibility mode, where &quot;# PCP&quot; is the identifying line suffix). Both metric labels and instances are represented as Open Metrics labels, with external instance names being quoted and the flattened PCP label hierarchy being presented with each value.</p>
<p>When metric <i>names</i> pattern matching is performed using the <i>filter</i> option, the default mode is glob-based matching. The <i>match</i> option can be used to instead request regex-based or exact-match metric filtering.</p>
 <pre>$ curl -s http://localhost:44322/metrics?names=proc.nprocs,kernel.pernode.cpu.intr,filesys.blocksize
# PCP5 proc.nprocs 3.8.99 u32 PM_INDOM_NULL instant none
# HELP proc_nprocs instantaneous number of processes
# TYPE proc_nprocs gauge
proc_nprocs {hostname=&quot;app1&quot;} 7
# PCP5 kernel.pernode.cpu.intr 60.0.66 u64 60.19 counter millisec
# HELP kernel_pernode_cpu_intr total interrupt CPU [...]
# TYPE kernel_pernode_cpu_intr counter
kernel_pernode_cpu_intr{hostname=&quot;app1&quot;,instname=&quot;node0&quot;} 25603
# PCP5 filesys.blocksize 60.5.9 u32 60.5 instant byte
# HELP filesys_blocksize Size of each block on mounted file[...]
# TYPE filesys_blocksize gauge
filesys_blocksize{hostname=&quot;app1&quot;,instname=&quot;/dev/sda1&quot;} 4096
filesys_blocksize{hostname=&quot;app1&quot;,instname=&quot;/dev/sda2&quot;} 4096</pre> <h2>SCALABLE TIME SERIES</h2>
<p>The fast, scalable time series query capabilities provided by the <b>pmseries</b>(1) command are also available through a REST API. These queries provide access to performance data (metric metadata and values) from multiple hosts simultaneously, and in a fashion suited to efficient retrieval by any number of web applications.</p>
<p>All requests in this group can be accompanied by an optional <i>client</i> parameter. The value passed in the request will be sent back in the response - all responses will be in JSON object form in this case, with top level &quot;client&quot; and &quot;result&quot; fields.</p>
<p>REST API clients can optionally submit an URL-encoded query string in the body of the HTTP request unless otherwise noted. In this case the POST method must be used instead of the GET method.</p> <h3>GET <i>/series/ping</i></h3>
<p>Simple liveness test for clients to check whether the server is up and supports the <i>/series</i> API.</p> <h3>GET <i>/series/query</i> - <b>pmSeriesQuery</b>(3)</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;">Parameters</td> <td style="text-align: center; border-right-style: solid;">Type</td> <td style="text-align: center;">Explanation</td> </tr> <tr> <td style="border-right-style: solid;">expr</td> <td style="border-right-style: solid;">string</td> <td>Query string in <b>pmseries</b>(1) format</td> </tr> <tr> <td style="border-right-style: solid;">client</td> <td style="border-right-style: solid;">string</td> <td>Request identifier sent back with response</td> </tr>
</table>
<p>Performs a time series query for either matching identifiers, or matching identifiers with series of time-stamped values.</p>
<p>The query is in the format described in <b>pmseries</b>(1) and is passed to the server via either the <i>expr</i> parameter (HTTP GET) or via the message body (HTTP POST).</p>
<p>When querying for time series matches only, no time window options are specified and matching series identifiers are returned in a JSON array.</p>
 <pre>$ curl -s 'http://localhost:44322/series/query?expr=disk.dev.read*' | pmjson
[
  &quot;9d8c7fb51ce160eb82e3669aac74ba675dfa8900&quot;,
  &quot;ddff1bfe286a3b18cebcbadc1678a68a964fbe9d&quot;,
  &quot;605fc77742cd0317597291329561ac4e50c0dd12&quot;
]</pre> <p>When querying for time series values as well, a time window must be specified as part of the query string. The simplest form is to just request the most recent sample.</p>
 <pre>$ curl -s 'http://localhost:44322/series/query?expr=disk.dev.read*[samples:1]' | pmjson
[
  {
    &quot;series&quot;: &quot;9d8c7fb51ce160eb82e3669aac74ba675dfa8900&quot;,
    &quot;instance&quot;: &quot;c3795d8b757506a2901c6b08b489ba56cae7f0d4&quot;,
    &quot;timestamp&quot;: 1547483646.2147431,
    &quot;value&quot;: &quot;12499&quot;
  }, {
    &quot;series&quot;: &quot;ddff1bfe286a3b18cebcbadc1678a68a964fbe9d&quot;,
    &quot;instance&quot;: &quot;6b08b489ba56cae7f0d4c3795d8b757506a2901c&quot;,
    &quot;timestamp&quot;: 1547485701.7431218,
    &quot;value&quot;: &quot;1118623&quot;
  }, {
    &quot;series&quot;: &quot;605fc77742cd0317597291329561ac4e50c0dd12&quot;,
    &quot;instance&quot;: &quot;c3795d8b757506a2901c6b08b489ba56cae7f0d4&quot;,
    &quot;timestamp&quot;: 1547483646.2147431,
    &quot;value&quot;: &quot;71661&quot;
  }
]</pre> <h3>GET <i>/series/values</i> - <b>pmSeriesValues</b>(3)</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;">Parameters</td> <td style="text-align: center; border-right-style: solid;">Type</td> <td style="text-align: center;">Explanation</td> </tr> <tr> <td style="border-right-style: solid;">series</td> <td style="border-right-style: solid;">string</td> <td>Comma-separated list of series identifiers</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">client</td> <td style="border-right-style: solid;">string</td> <td>Request identifier sent back with response</td> </tr> <tr> <td style="border-right-style: solid;">samples</td> <td style="border-right-style: solid;">number</td> <td>Count of samples to return</td> </tr> <tr> <td style="border-right-style: solid;">interval</td> <td style="border-right-style: solid;">string</td> <td>Time between successive samples</td> </tr> <tr> <td style="border-right-style: solid;">start</td> <td style="border-right-style: solid;">string</td> <td>Sample window start time</td> </tr> <tr> <td style="border-right-style: solid;">finish</td> <td style="border-right-style: solid;">string</td> <td>Sample window end time</td> </tr> <tr> <td style="border-right-style: solid;">offset</td> <td style="border-right-style: solid;">string</td> <td>Sample window offset</td> </tr> <tr> <td style="border-right-style: solid;">align</td> <td style="border-right-style: solid;">string</td> <td>Sample time alignment</td> </tr> <tr> <td style="border-right-style: solid;">zone</td> <td style="border-right-style: solid;">string</td> <td>Time window timezone</td> </tr>
</table>
<p>Performs values retrievals for one or more time series identifiers. The JSON response contains the same information as the <b>pmseries</b> -<b>q</b>/--<b>query</b> option using any of the time window parameters described on <b>pmseries</b>(1). If no time window parameters are specified, the single most recent value observed is retrieved.</p>
 <pre>$ curl -s http://localhost:44322/series/values?series=605fc77742cd0317597291329561ac4e50c0dd12 | pmjson
[
  {
    &quot;series&quot;: &quot;605fc77742cd0317597291329561ac4e50c0dd12&quot;,
    &quot;timestamp&quot;: 1317633022959.959241041,
    &quot;value&quot;: &quot;71660&quot;
  }
]</pre> <h3>GET <i>/series/descs</i> - <b>pmSeriesDescs</b>(3)</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;">Parameters</td> <td style="text-align: center; border-right-style: solid;">Type</td> <td style="text-align: center;">Explanation</td> </tr> <tr> <td style="border-right-style: solid;">series</td> <td style="border-right-style: solid;">string</td> <td>Comma-separated list of series identifiers</td> </tr> <tr> <td style="border-right-style: solid;">client</td> <td style="border-right-style: solid;">string</td> <td>Request identifier sent back with response</td> </tr>
</table>
<p>Performs a descriptor lookup for one or more time series identifiers. The JSON response contains the same information as the <b>pmseries</b> -<b>d</b>/--<b>desc</b> option.</p>
 <pre>$ curl -s http://localhost:44322/series/descs?series=605fc77742cd0317597291329561ac4e50c0dd12 | pmjson
[
  {
    &quot;series&quot;: &quot;605fc77742cd0317597291329561ac4e50c0dd12&quot;,
    &quot;source&quot;: &quot;f5ca7481da8c038325d15612bb1c6473ce1ef16f&quot;,
    &quot;pmid&quot;: &quot;60.0.4&quot;,
    &quot;indom&quot;: &quot;60.1&quot;,
    &quot;semantics&quot;: &quot;counter&quot;,
    &quot;type&quot;: &quot;u32&quot;,
    &quot;units&quot;: &quot;count&quot;,
  }
]</pre> <h3>GET <i>/series/labels</i> - <b>pmSeriesLabels</b>(3), <b>pmSeriesLabelValues</b>(3)</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;">Parameters</td> <td style="text-align: center; border-right-style: solid;">Type</td> <td style="text-align: center;">Explanation</td> </tr> <tr> <td style="border-right-style: solid;">series</td> <td style="border-right-style: solid;">string</td> <td>Comma-separated list of series identifiers</td> </tr> <tr> <td style="border-right-style: solid;">match</td> <td style="border-right-style: solid;">string</td> <td>Glob pattern string to match on all labels</td> </tr> <tr> <td style="border-right-style: solid;">name</td> <td style="border-right-style: solid;">string</td> <td>Find all known label values for given name</td> </tr> <tr> <td style="border-right-style: solid;">names</td> <td style="border-right-style: solid;">string</td> <td>Comma-separated list of label names</td> </tr> <tr> <td style="border-right-style: solid;">client</td> <td style="border-right-style: solid;">string</td> <td>Request identifier sent back with response</td> </tr>
</table>
<p>This command operates in one of three modes. It can perform a label set lookup for one or more time series identifiers, when given the <i>series</i> parameter). It can produce a list of all known label names, in the absence of <i>name</i>, <i>names</i> or <i>series</i> parameters. The JSON responses for these modes contains the same information as the <b>pmseries</b> -<b>l</b>/--<b>labels</b> option.</p>
<p>Alternatively, it can produce a list of all known label values for a given label <i>name</i> or <i>names</i>. The JSON response for this mode contains the same information as the <b>pmseries</b> -<b>v</b>/--<b>values</b> option.</p>
 <pre>$ curl -s http://localhost:44322/series/labels?series=605fc77742cd0317597291329561ac4e50c0dd12 | pmjson
[
  {
    &quot;series&quot;: &quot;605fc77742cd0317597291329561ac4e50c0dd12&quot;,
    &quot;labels&quot;: {
      &quot;agent&quot;: &quot;linux&quot;,
      &quot;domainname&quot;: &quot;acme.com&quot;,
      &quot;groupid&quot;: 1000,
      &quot;hostname&quot;: &quot;www.acme.com&quot;,
      &quot;latitude&quot;: -25.28496,
      &quot;longitude&quot;: 152.87886,
      &quot;machineid&quot;: &quot;295b16e3b6074cc8bdbda8bf96f6930a&quot;,
      &quot;platform&quot;: &quot;dev&quot;,
      &quot;userid&quot;: 1000
    }
  }
]</pre> <p>Alternatively, with no <i>name</i>, <i>names</i> or <i>series</i> parameters, return the list of all known label names.</p>
 <pre>$ curl -s http://localhost:44322/series/labels | pmjson
[
    &quot;agent&quot;,
    &quot;appversion&quot;,
    &quot;domainname&quot;,
    &quot;groupid&quot;,
    &quot;hostname&quot;,
    &quot;jobid&quot;,
    &quot;latitude&quot;,
    &quot;longitude&quot;,
    &quot;machineid&quot;,
    &quot;platform&quot;,
    &quot;userid&quot;
]</pre> <p>Use the <i>name</i> or <i>names</i> parameters to find all possible label values for the given name(s).</p>
 <pre>$ curl -s http://localhost:44322/series/labels?names=hostname,domainname | pmjson
{
    &quot;hostname&quot;: [ &quot;app&quot;, &quot;nas&quot; ],
    &quot;domainname&quot;: [ &quot;acme.com&quot; ]
}</pre> <h3>GET <i>/series/metrics</i> - <b>pmSeriesMetrics</b>(3)</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;">Parameters</td> <td style="text-align: center; border-right-style: solid;">Type</td> <td style="text-align: center;">Explanation</td> </tr> <tr> <td style="border-right-style: solid;">series</td> <td style="border-right-style: solid;">string</td> <td>Comma-separated list of series identifiers</td> </tr> <tr> <td style="border-right-style: solid;">match</td> <td style="border-right-style: solid;">string</td> <td>Glob pattern string to match on all names</td> </tr> <tr> <td style="border-right-style: solid;">client</td> <td style="border-right-style: solid;">string</td> <td>Request identifier sent back with response</td> </tr>
</table>
<p>Performs a metric name lookup for one or more time series identifiers. The JSON response contains the same information as the <b>pmseries</b> -<b>m</b>/--<b>metrics</b> option.</p>
 <pre>$ curl -s http://localhost:44322/series/metrics?series=605fc77742cd0317597291329561ac4e50c0dd12 | pmjson
[
  {
    &quot;series&quot;: &quot;605fc77742cd0317597291329561ac4e50c0dd12&quot;,
    &quot;name&quot;: &quot;disk.dev.read_bytes&quot;
  }
]</pre> <p>Alternatively, with no <i>series</i> argument, this request will return the list of all known metric names.</p>
 <pre>$ curl -s http://localhost:44322/series/metrics | pmjson
[
    &quot;disk.dev.read&quot;,
    &quot;disk.dev.read_bytes&quot;,
    &quot;disk.dev.read_merge&quot;,
    &quot;kernel.all.load&quot;,
    &quot;kernel.all.pswitch&quot;,
    ...
]</pre> <h3>GET <i>/series/sources</i> - <b>pmSeriesSources</b>(3)</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;">Parameters</td> <td style="text-align: center; border-right-style: solid;">Type</td> <td style="text-align: center;">Explanation</td> </tr> <tr> <td style="border-right-style: solid;">series</td> <td style="border-right-style: solid;">string</td> <td>Comma-separated list of source identifiers</td> </tr> <tr> <td style="border-right-style: solid;">match</td> <td style="border-right-style: solid;">string</td> <td>Glob pattern string to match on all sources</td> </tr> <tr> <td style="border-right-style: solid;">client</td> <td style="border-right-style: solid;">string</td> <td>Request identifier sent back with response</td> </tr>
</table>
<p>Performs a lookup for one or more time series sources, returning an array of all PMAPI context names used to access the time series from that source. The JSON response contains the same information as the <b>pmseries</b> -<b>S</b>/--<b>source</b> option.</p>
 <pre>$ curl -s http://localhost:44322/series/sources?source=2cd6a38f9339f2dd1f0b4775bda89a9e7244def6 | pmjson
[
  {
    &quot;source&quot;: &quot;2cd6a38f9339f2dd1f0b4775bda89a9e7244def6&quot;,
    &quot;context&quot;: [
      &quot;/var/log/pcp/pmlogger/acme&quot;,
      &quot;www.acme.com&quot;
    ]
  }
]</pre> <h3>GET <i>/series/instances</i> - <b>pmSeriesInstances</b>(3)</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;">Parameters</td> <td style="text-align: center; border-right-style: solid;">Type</td> <td style="text-align: center;">Explanation</td> </tr> <tr> <td style="border-right-style: solid;">series</td> <td style="border-right-style: solid;">string</td> <td>Comma-separated list of series identifiers</td> </tr> <tr> <td style="border-right-style: solid;">match</td> <td style="border-right-style: solid;">string</td> <td>Glob pattern string to match on all instances</td> </tr> <tr> <td style="border-right-style: solid;">client</td> <td style="border-right-style: solid;">string</td> <td>Request identifier sent back with response</td> </tr>
</table>
<p>Provide instance identifiers and names for one or more time series identifiers. The JSON response contains the same information as the <b>pmseries</b> -<b>i</b>/--<b>instance</b> option.</p>
 <pre>$ curl -s http://localhost:44322/series/instances?series=605fc77742cd0317597291329561ac4e50c0dd12 | pmjson
[
  {
    &quot;series&quot;: &quot;605fc77742cd0317597291329561ac4e50c0dd12&quot;,
    &quot;source&quot;: &quot;97261ac7742cd4e50c0d03175913295d12605fc7&quot;,
    &quot;instance&quot;: &quot;c3795d8b757506a2901c6b08b489ba56cae7f0d4&quot;
    &quot;id&quot;: 1,
    &quot;name&quot;: &quot;sda&quot;,
  }, {
    &quot;series&quot;: &quot;605fc77742cd0317597291329561ac4e50c0dd12&quot;,
    &quot;source&quot;: &quot;97261ac7742cd4e50c0d03175913295d12605fc7&quot;,
    &quot;instance&quot;: &quot;57506a2901c6b08b489ba56cae7f0d4c3795d8b7&quot;
    &quot;id&quot;: 2,
    &quot;name&quot;: &quot;sdb&quot;,
  }
]</pre> <p>Alternatively, with no <i>series</i> argument, this request will return the list of all known instance names.</p>
 <pre>$ curl -s http://localhost:44322/series/instances | pmjson
[
    &quot;1 minute&quot;,
    &quot;5 minute&quot;,
    &quot;15 minute&quot;,
    &quot;cpu0&quot;,
    &quot;cpu1&quot;,
    &quot;cpu2&quot;,
    &quot;cpu3&quot;,
    &quot;node0&quot;,
    &quot;node1&quot;,
    &quot;sda&quot;,
    &quot;sdb&quot;,
    ...
]</pre> <h3>GET <i>/series/load</i> - <b>pmSeriesLoad</b>(3)</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;">Parameters</td> <td style="text-align: center; border-right-style: solid;">Type</td> <td style="text-align: center;">Explanation</td> </tr> <tr> <td style="border-right-style: solid;">expr</td> <td style="border-right-style: solid;">string</td> <td>Source load string in <b>pmseries</b>(1) format</td> </tr> <tr> <td style="border-right-style: solid;">client</td> <td style="border-right-style: solid;">string</td> <td>Request identifier sent back with response</td> </tr>
</table>
<p>Load time series performance data from the specified source into the key-value server cache. This request is equivalent to the <b>pmseries</b> -<b>l</b>/--<b>load</b> option.</p>
 <pre>$ curl -s http://localhost:44322/series/load?expr={source.name:&quot;/var/log/pcp/pmlogger/acme&quot;}
{
  &quot;success&quot;: true
}</pre> <h2>FULL TEXT SEARCH</h2>
<p>The full text search capabilities provided by the <b>pmsearch</b>(1) command are also available through a REST API. These queries provide access to an index over performance metric names, instances, instance domains and help text, suitable for a metric search engine, and in a fashion suited to efficient querying by any number of web applications.</p>
<p>In order to use this functionality, the optional <i>ValkeySearch</i> module must be loaded in the key-value server at the time <b>pmproxy</b> is started, such that metrics, instances and help text it discovers can be automatically indexed.</p>
 <h3>GET <i>/search/text</i> - <b>pmSearchTextQuery</b>(3)</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;">Parameters</td> <td style="text-align: center; border-right-style: solid;">Type</td> <td style="text-align: center;">Explanation</td> </tr> <tr> <td style="border-right-style: solid;">query</td> <td style="border-right-style: solid;">string</td> <td>Query string in <b>pmsearch</b>(1) format</td> </tr> <tr> <td style="border-right-style: solid;">highlight</td> <td style="border-right-style: solid;">fields</td> <td>Include matching markup in response fields</td> </tr> <tr> <td style="border-right-style: solid;">offset</td> <td style="border-right-style: solid;">number</td> <td>Result offset cursor for pagination</td> </tr> <tr> <td style="border-right-style: solid;">limit</td> <td style="border-right-style: solid;">number</td> <td>Maximum results to include in response</td> </tr> <tr> <td style="border-right-style: solid;">field</td> <td style="border-right-style: solid;">fields</td> <td>Queried fields (defaults to all)</td> </tr> <tr> <td style="border-right-style: solid;">return</td> <td style="border-right-style: solid;">fields</td> <td>Fields to actually return (defaults to all)</td> </tr> <tr> <td style="border-right-style: solid;">type</td> <td style="border-right-style: solid;">types</td> <td>Entity types to filter (defaults to all)</td> </tr>
</table>
<p>Performs a text search query across metrics and instance domains - all forms of names and help texts.</p>
<p>The mandatory search string is further described in <b>pmsearch</b>(1) and is passed to the server via the <i>query</i> parameter (HTTP GET).</p>
 <pre>$ curl -s http://localhost:44322/search/text?query=halt | pmjson
{
  &quot;total&quot;: 2,
  &quot;offset&quot;: 0,
  &quot;limit&quot;: 10,
  &quot;elapsed&quot;: 0.000504,
  &quot;results&quot;: [
    {
      &quot;name&quot;: &quot;kvm.halt_exits&quot;,
      &quot;type&quot;: &quot;metric&quot;,
      &quot;indom&quot;: &quot;95.0.4&quot;,
      &quot;oneline&quot;: &quot;Number of guest exits due to halt calls.&quot;,
      &quot;helptext&quot;: &quot;This type of exit is usually seen when a guest is idle.&quot;
    },
    {
      &quot;name&quot;: &quot;kvm.halt_wakeup&quot;,
      &quot;type&quot;: &quot;metric&quot;,
      &quot;indom&quot;: &quot;95.0.6&quot;,
      &quot;oneline&quot;: &quot;Number of wakeups from a halt.&quot;,
    }
  ]
}</pre> <p>The available search entity <i>types</i> are <i>metric</i>, <i>indom</i> and <i>instance</i>. Query parameters <i>highlight</i> and <i>field</i> take <i>name</i>, <i>oneline</i> and <i>helptext</i>.</p>
<p>Query parameter <i>return</i> takes <i>name</i>, <i>type</i>, <i>oneline</i>, <i>helptext</i>, <i>indom</i>. There is typically both a name and help text associated with metrics. Contents of these are then matched against <i>query</i>. An instance domain has help text and a numeric identifier, while instances have a name only (which can be searched).</p> <h3>GET <i>/search/suggest</i> - <b>pmSearchTextSuggest</b>(3)</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;">Parameters</td> <td style="text-align: center; border-right-style: solid;">Type</td> <td style="text-align: center;">Explanation</td> </tr> <tr> <td style="border-right-style: solid;">query</td> <td style="border-right-style: solid;">string</td> <td>Search query for search engine</td> </tr> <tr> <td style="border-right-style: solid;">limit</td> <td style="border-right-style: solid;">number</td> <td>Max results to include in response</td> </tr>
</table>
<p>Provides search query suggestions, that is, metric and instance names.</p>
<p>The mandatory search string is further described in <b>pmsearch</b>(1) and is passed to the server via the <i>query</i> parameter (HTTP GET).</p>
 <pre>$ curl -s http://localhost:44322/search/suggest?query=disk&amp;limit=4 | pmjson
[
    &quot;disk.all.avactive&quot;,
    &quot;disk.all.aveq&quot;,
    &quot;disk.all.blkread&quot;,
    &quot;disk.all.blktotal&quot;
]</pre> <h3>GET <i>/search/indom</i> - <b>pmSearchTextInDom</b>(3)</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;">Parameters</td> <td style="text-align: center; border-right-style: solid;">Type</td> <td style="text-align: center;">Explanation</td> </tr> <tr> <td style="border-right-style: solid;">query</td> <td style="border-right-style: solid;">string</td> <td>Target indom for search engine</td> </tr> <tr> <td style="border-right-style: solid;">offset</td> <td style="border-right-style: solid;">number</td> <td>Result offset cursor for pagination</td> </tr> <tr> <td style="border-right-style: solid;">limit</td> <td style="border-right-style: solid;">number</td> <td>M results to include in response</td> </tr>
</table>
<p>Provides all entities (instances, metrics) related to indom, including itself, that is passed to the server via the <i>query</i> parameter.</p> <h3>GET <i>/search/info</i> - <b>pmSearchInfo</b>(3)</h3>
<p>Provides metrics relating to operation of the search engine, in particular showing document and text record counts.</p>
 <pre>$ curl -s http://localhost:44322/search/info | pmjson
{
    &quot;docs&quot;: 1589,
    &quot;terms&quot;: 3855,
    &quot;records&quot;: 116831,
    &quot;records_per_doc_avg&quot;: 73.52,
    &quot;bytes_per_record_avg&quot;: 6.36,
    &quot;inverted_sz_mb&quot;: 0.71,
    &quot;inverted_cap_mb&quot;: 0.00,
    &quot;inverted_cap_ovh&quot;: 0.00,
    &quot;skip_index_size_mb&quot;: 0.00,
    &quot;score_index_size_mb&quot;: 0.00,
    &quot;offsets_per_term_avg&quot;: 9.41,
    &quot;offset_bits_per_record_avg&quot;: 8.00
}</pre> <h2>PMAPI HOST SERVICES</h2>
<p>The live performance collection facilities available from <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) can also be accessed through a REST API.</p>
<p>All requests are performed on the web server host by default, unless either a <i>hostspec</i> or <i>context</i> parameter is provided. <i>hostname</i> can be used in place of <i>hostspec</i>.</p>
<p>Context identifiers are used as a persistent way to refer to PMAPI contexts across related web requests. These contexts expire after a configurable period of disuse, and are either explicitly allocated using the <i>/pmapi/context</i> interface, or implicitly allocated using other interfaces.</p>
<p>The timeout interval is configurable at context creation time, and as such the <i>polltimeout</i> parameter can be used anywhere the <i>hostspec</i> is specified. It sets the context timeout in terms of length of inactive time. The unit for the timeout value is seconds and the default is 5.</p>
<p>To specify a specific existing context in any PMAPI web request, the endpoints can be accessed with either the <i>context</i> parameter or embedded in the endpoint URL itself, such as <b>/pmapi/[number]/fetch</b>.</p> <h3>GET <i>/pmapi/context</i> - <b><a href="/docs/linux/man/3-pmnewcontext/">pmNewContext</a></b>(3)</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;">Parameters</td> <td style="text-align: center; border-right-style: solid;">Type</td> <td style="text-align: center;">Explanation</td> </tr> <tr> <td style="border-right-style: solid;">hostspec</td> <td style="border-right-style: solid;">string</td> <td>Host specification as described in <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1)</td> </tr> <tr> <td style="border-right-style: solid;">polltimeout</td> <td style="border-right-style: solid;">number</td> <td>Seconds of inactivity before closing context</td> </tr> <tr> <td style="border-right-style: solid;">client</td> <td style="border-right-style: solid;">string</td> <td>Request identifier sent back with response</td> </tr>
</table>
<p>To create a context for live sampling, a web client can access any <i>/pmapi</i> URL (optionally using the <i>hostspec</i> or <i>context</i> parameter). If no context exists, a new one will be created for that web client, and its identifier returned for future accesses.</p>
<p>However, <i>/pmapi/context</i> is provided as a dedicated URL for applications wishing to explicitly create the contexts they use.</p>
<p>If successful, the server responds with a HTTP 200 (OK) code and JSON message body of the form:</p>
 <pre>$ curl -s http://localhost:44322/pmapi/context?hostspec=www.acme.com&amp;polltimeout=0.5 | pmjson
{
  &quot;context&quot;: 348734,
  &quot;source&quot;: &quot;05af7f3eb840277fd3cfa91f90ef0067199743c&quot;,
  &quot;hostspec&quot;: &quot;www.acme.com&quot;,
  &quot;labels&quot;: {
    &quot;domainname&quot;: &quot;acme.com&quot;,
    &quot;groupid&quot;: 1000,
    &quot;hostname&quot;: &quot;www.acme.com&quot;,
    &quot;machineid&quot;: &quot;295b7623b6074cc8bdbda8bf96f6930a&quot;
    &quot;platform&quot;: &quot;dev&quot;,
    &quot;userid&quot;: 1000
  }
}</pre> <p>The context (a 32-bit unsigned decimal number) can then be used with all later requests.</p>
<p>In the case of a <i>hostspec</i> containing authentication information, such as a username, the server will follow the HTTP Basic Authentication protocol to ascertain necessary authentication details from the user, providing the client web application an opportunity to request these from the user.</p> <h3>GET <i>/pmapi/metric</i> - <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3), <b>pmLookupLabels</b>(3), <b><a href="/docs/linux/man/3-pmlookupname/">pmLookupName</a></b>(3), <b><a href="/docs/linux/man/3-pmlookuptext/">pmLookupText</a></b>(3)</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;">Parameters</td> <td style="text-align: center; border-right-style: solid;">Type</td> <td style="text-align: center;">Explanation</td> </tr> <tr> <td style="border-right-style: solid;">name</td> <td style="border-right-style: solid;">string</td> <td>An individual metric name</td> </tr> <tr> <td style="border-right-style: solid;">names</td> <td style="border-right-style: solid;">string</td> <td>Comma-separated list of metric names</td> </tr> <tr> <td style="border-right-style: solid;">pmid</td> <td style="border-right-style: solid;">pmID</td> <td>Numeric or <b><a href="/docs/linux/man/3-pmidstr/">pmIDStr</a></b>(3) metric identifier</td> </tr> <tr> <td style="border-right-style: solid;">pmids</td> <td style="border-right-style: solid;">string</td> <td>Comma-separated numeric or <b><a href="/docs/linux/man/3-pmidstr/">pmIDStr</a></b>(3) pmIDs</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">prefix</td> <td style="border-right-style: solid;">string</td> <td>Metric namespace component as in <b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5)</td> </tr> <tr> <td style="border-right-style: solid;">hostspec</td> <td style="border-right-style: solid;">string</td> <td>Host specification as described in <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1)</td> </tr> <tr> <td style="border-right-style: solid;">context</td> <td style="border-right-style: solid;">number</td> <td>Web context number (optional like hostspec)</td> </tr> <tr> <td style="border-right-style: solid;">polltimeout</td> <td style="border-right-style: solid;">number</td> <td>Seconds of inactivity before context closed</td> </tr> <tr> <td style="border-right-style: solid;">client</td> <td style="border-right-style: solid;">string</td> <td>Request identifier sent back with response</td> </tr>
</table>
<p>The <i>metric</i> endpoint provides detailed PMAPI metric metadata for one or more metrics. If no parameters are supplied, the response will be for all metrics found when traversing the entire Performance Metrics Name Space (PMNS).</p>
<p>The <i>prefix</i> parameter can be used to specify a subtree of the PMNS for traversal. Alternatively, a specific metric or comma-separated list of metrics can be specified using either <i>name</i> or <i>names</i></p>
<p>The server response is a JSON document that provides metric metadata as an array.</p>
 <pre>$ curl -s http://localhost:44322/pmapi/metric?names=kernel.all.load,disk.all.read | pmjson
{
  &quot;context&quot;: 348734,
  &quot;metrics&quot;: [
    {
      &quot;name&quot;: &quot;kernel.all.load&quot;,
      &quot;pmid&quot;: &quot;60.2.0&quot;,
      &quot;indom&quot;: &quot;60.2&quot;,
      &quot;type&quot;: &quot;FLOAT&quot;,
      &quot;sem&quot;: &quot;instant&quot;,
      &quot;units&quot;: &quot;none&quot;,
      &quot;series&quot;: &quot;d2b28c7f6dc0d69ffd21dba7ba955e78c37719b&quot;,
      &quot;source&quot;: &quot;05af7f3eb840277fd3cfa91f90ef0067199743c&quot;,
      &quot;labels&quot;: {
        &quot;agent&quot;: &quot;linux&quot;,
        &quot;domainname&quot;: &quot;acme.com&quot;,
        &quot;groupid&quot;: 1000,
        &quot;hostname&quot;: &quot;www.acme.com&quot;,
        &quot;platform&quot;: &quot;dev&quot;,
        &quot;userid&quot;: 1000
      },
      &quot;text-oneline&quot;: &quot;1, 5 and 15 minute load average&quot;
    },
    {
      &quot;name&quot;: &quot;disk.all.read&quot;,
      &quot;pmid&quot;: &quot;60.0.24&quot;,
      &quot;type&quot;: &quot;U64&quot;,
      &quot;sem&quot;: &quot;counter&quot;,
      &quot;units&quot;: &quot;count&quot;,
      &quot;series&quot;: &quot;d2b28c7f6dc0d69ffd21dba7ba955e78c37719b&quot;,
      &quot;source&quot;: &quot;05af7f3eb840277fd3cfa91f90ef0067199743c&quot;,
      &quot;labels&quot;: {
        &quot;agent&quot;: &quot;linux&quot;,
        &quot;domainname&quot;: &quot;acme.com&quot;,
        &quot;groupid&quot;: 1000,
        &quot;hostname&quot;: &quot;www.acme.com&quot;,
        &quot;platform&quot;: &quot;dev&quot;,
        &quot;userid&quot;: 1000
      },
      &quot;text-oneline&quot;: &quot;total read operations, summed for all disks&quot;,
      &quot;text-help&quot;: &quot;Cumulative number of disk read operations [...]&quot;
    }
  ]
}</pre><p>Most of the fields are directly transcribed from the PMAPI calls for metric descriptors, labels and help text mentioned above and are exactly as would be observed using the <b><a href="/docs/linux/man/1-pminfo/">pminfo</a></b>(1) command with the -<b>dlmstT</b> options.</p><p>The semantics, type and units fields are as returned by <b><a href="/docs/linux/man/3-pmtypestr/">pmTypeStr</a></b>(3), <b><a href="/docs/linux/man/3-pmunitsstr/">pmUnitsStr</a></b>(3) and <b>pmSemStr</b>(3).</p> <h3>GET <i>/pmapi/fetch</i> - <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3)</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;">Parameters</td> <td style="text-align: center; border-right-style: solid;">Type</td> <td style="text-align: center;">Explanation</td> </tr> <tr> <td style="border-right-style: solid;">delta</td> <td style="border-right-style: solid;">string</td> <td>Sampling interval in <b><a href="/docs/linux/man/3-pmparseinterval/">pmParseInterval</a></b>(3) form</td> </tr> <tr> <td style="border-right-style: solid;">name</td> <td style="border-right-style: solid;">string</td> <td>An individual metric name</td> </tr> <tr> <td style="border-right-style: solid;">names</td> <td style="border-right-style: solid;">string</td> <td>Comma-separated list of metric names</td> </tr> <tr> <td style="border-right-style: solid;">pmid</td> <td style="border-right-style: solid;">pmID</td> <td>Numeric or <b><a href="/docs/linux/man/3-pmidstr/">pmIDStr</a></b>(3) metric identifier</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">pmids</td> <td style="border-right-style: solid;">string</td> <td>Comma-separated numeric or <b><a href="/docs/linux/man/3-pmidstr/">pmIDStr</a></b>(3) pmIDs</td> </tr> <tr> <td style="border-right-style: solid;">hostspec</td> <td style="border-right-style: solid;">string</td> <td>Host specification as described in <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1)</td> </tr> <tr> <td style="border-right-style: solid;">context</td> <td style="border-right-style: solid;">number</td> <td>Web context number (optional like hostspec)</td> </tr> <tr> <td style="border-right-style: solid;">polltimeout</td> <td style="border-right-style: solid;">number</td> <td>Seconds of inactivity before context closed</td> </tr> <tr> <td style="border-right-style: solid;">client</td> <td style="border-right-style: solid;">string</td> <td>Request identifier sent back with response</td> </tr>
</table>
<p>This request fetches (samples) current values for given metrics.</p>
<p>If any of the names or pmids provided are valid, the response is a JSON document that provides the values for all instances of the metrics, unless a instance profile has been set for the web context (see section on InDom profiles below).</p>
 <pre>$ curl -s http://localhost:44322/pmapi/fetch?names=kernel.all.load,disk.all.read | pmjson
{
  &quot;context&quot;: 348734,
  &quot;timestamp&quot;: 1547483646.2147431,
  &quot;values&quot;: [
    {
      &quot;pmid&quot;: &quot;60.2.0&quot;,
      &quot;name&quot;: &quot;kernel.all.load&quot;,
      &quot;instances:&quot; [
        { &quot;instance&quot;: 1, &quot;value&quot;: 0.1 },
        { &quot;instance&quot;: 5, &quot;value&quot;: 0.17 },
        { &quot;instance&quot;: 15, &quot;value&quot;: 0.22 }
      ]
    },
    {
      &quot;pmid&quot;:&quot;60.0.24&quot;,
      &quot;name&quot;:&quot;disk.all.read&quot;,
      &quot;instances:&quot; [
        { &quot;instance&quot;: null, &quot;value&quot;: 639231 }
      ]
    }
  ]
}</pre><p>The response fields map directly to fields from the underlying <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3) sampling interface.</p><p>Numeric metric types are represented as JSON integer or floating-point values. Strings are passed verbatim, except that non-ASCII values are replaced with a Unicode 0xFFFD replacement character code.</p>
<p>In backward compatibility mode the timestamp is presented as a JSON map with second (sec) and microsecond (us) fields, instead of using the more compact floating point representation shown above.</p> <h3>GET <i>/pmapi/children</i> - <b><a href="/docs/linux/man/3-pmgetchildren/">pmGetChildren</a></b>(3), <b><a href="/docs/linux/man/3-pmgetchildrenstatus/">pmGetChildrenStatus</a></b>(3)</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;">Parameters</td> <td style="text-align: center; border-right-style: solid;">Type</td> <td style="text-align: center;">Explanation</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">prefix</td> <td style="border-right-style: solid;">string</td> <td>Metric namespace component as in <b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5)</td> </tr> <tr> <td style="border-right-style: solid;">hostspec</td> <td style="border-right-style: solid;">string</td> <td>Host specification as described in <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1)</td> </tr> <tr> <td style="border-right-style: solid;">context</td> <td style="border-right-style: solid;">number</td> <td>Web context number (optional like hostspec)</td> </tr> <tr> <td style="border-right-style: solid;">polltimeout</td> <td style="border-right-style: solid;">number</td> <td>Seconds of inactivity before context closed</td> </tr> <tr> <td style="border-right-style: solid;">client</td> <td style="border-right-style: solid;">string</td> <td>Request identifier sent back with response</td> </tr>
</table>
<p>The <i>children</i> endpoint provides iterative namespace traversal for a context. If no parameters are supplied, the response will describe the direct descendants of the Performance Metrics Name Space (PMNS) root.</p>
<p>The <i>prefix</i> parameter can be used to specify a subtree of the PMNS for traversal.</p>
<p>The server response is a JSON document that provides the set of leaf and non-leaf nodes below the given namespace node or root.</p>
 <pre>$ curl -s http://localhost:44322/pmapi/children?prefix=mem | pmjson
{
  &quot;context&quot;: 348734,
  &quot;name&quot;: &quot;mem&quot;,
  &quot;leaf&quot;: [
    &quot;physmem&quot;,
    &quot;freemem&quot;
  ],
  &quot;nonleaf&quot;: [
    &quot;util&quot;,
    &quot;numa&quot;,
    &quot;vmstat&quot;,
    &quot;buddyinfo&quot;,
    &quot;slabinfo&quot;,
    &quot;zoneinfo&quot;,
    &quot;ksm&quot;
  ]
}</pre> <h3>GET <i>/pmapi/indom</i> - <b><a href="/docs/linux/man/3-pmgetindom/">pmGetInDom</a></b>(3), <b><a href="/docs/linux/man/3-pmnameindom/">pmNameInDom</a></b>(3), <b><a href="/docs/linux/man/3-pmlookupindom/">pmLookupInDom</a></b>(3)</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;">Parameters</td> <td style="text-align: center; border-right-style: solid;">Type</td> <td style="text-align: center;">Explanation</td> </tr> <tr> <td style="border-right-style: solid;">iname</td> <td style="border-right-style: solid;">string</td> <td>Comma-separated list of instance names</td> </tr> <tr> <td style="border-right-style: solid;">indom</td> <td style="border-right-style: solid;">pmInDom</td> <td>Numeric or <b><a href="/docs/linux/man/3-pmindomstr/">pmInDomStr</a></b>(3) instance domain</td> </tr> <tr> <td style="border-right-style: solid;">instance</td> <td style="border-right-style: solid;">number</td> <td>Comma-separated list of instance numbers</td> </tr> <tr> <td style="border-right-style: solid;">match</td> <td style="border-right-style: solid;">string</td> <td>Pattern matching style (exact, glob or regex)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">name</td> <td style="border-right-style: solid;">string</td> <td>An individual metric name</td> </tr> <tr> <td style="border-right-style: solid;">hostspec</td> <td style="border-right-style: solid;">string</td> <td>Host specification as described in <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1)</td> </tr> <tr> <td style="border-right-style: solid;">context</td> <td style="border-right-style: solid;">number</td> <td>Web context number (optional like hostspec)</td> </tr> <tr> <td style="border-right-style: solid;">polltimeout</td> <td style="border-right-style: solid;">number</td> <td>Seconds of inactivity before context closed</td> </tr> <tr> <td style="border-right-style: solid;">client</td> <td style="border-right-style: solid;">string</td> <td>Request identifier sent back with response</td> </tr>
</table>
<p>This request lists the current instances of an instance domain. The instance domain is either specified directly (in numeric or string form) or indirectly, by association with the specified metric.</p>
<p>The request can be further qualified with a comma-separated list of the instances to report on, either by name or number, using the <i>instance</i> and <i>iname</i> parameters.</p>
<p>In the case of instance name qualifiers, these will be matched by exact string comparison by default. Alternatively, the match parameter can be used to specify that regular expression or glob pattern matching should be used instead.</p>
<p>The response is a JSON document that provides the instance domain metadata as an array.</p>
 <pre>$ curl -s http://localhost:44322/pmapi/indom?name=kernel.all.load | pmjson
{
  &quot;context&quot;: 348734,
  &quot;indom&quot;: &quot;60.2&quot;,
  &quot;labels&quot;: {
    &quot;domainname&quot;: &quot;acme.com&quot;,
    &quot;groupid&quot;: 1000,
    &quot;hostname&quot;: &quot;www.acme.com&quot;,
    &quot;machineid&quot;: &quot;295b7623b6074cc8bdbda8bf96f6930a&quot;
    &quot;platform&quot;: &quot;dev&quot;,
    &quot;userid&quot;: 1000
  },
  &quot;instances&quot;: [
    {
      &quot;instance&quot;: 1,
      &quot;name&quot;: &quot;1 minute&quot;
      &quot;labels&quot;: { ... },
    },
    {
      &quot;instance&quot;: 5,
      &quot;name&quot;: &quot;5 minute&quot;
      &quot;labels&quot;: { ... },
    },
    {
      &quot;instance&quot;: 15,
      &quot;name&quot;: &quot;15 minute&quot;
      &quot;labels&quot;: { ...  },
    }
  ]
}</pre> <h3>GET <i>/pmapi/profile</i> - <b><a href="/docs/linux/man/3-pmaddprofile/">pmAddProfile</a></b>(3), <b><a href="/docs/linux/man/3-pmdelprofile/">pmDelProfile</a></b>(3)</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;">Parameters</td> <td style="text-align: center; border-right-style: solid;">Type</td> <td style="text-align: center;">Explanation</td> </tr> <tr> <td style="border-right-style: solid;">iname</td> <td style="border-right-style: solid;">string</td> <td>Comma-separated list of instance names</td> </tr> <tr> <td style="border-right-style: solid;">indom</td> <td style="border-right-style: solid;">pmInDom</td> <td>Numeric or <b><a href="/docs/linux/man/3-pmindomstr/">pmInDomStr</a></b>(3) instance domain</td> </tr> <tr> <td style="border-right-style: solid;">instance</td> <td style="border-right-style: solid;">number</td> <td>Comma-separated list of instance numbers</td> </tr> <tr> <td style="border-right-style: solid;">expr</td> <td style="border-right-style: solid;">string</td> <td>One of &quot;add&quot; or &quot;del&quot; (mandatory).</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">match</td> <td style="border-right-style: solid;">string</td> <td>Pattern matching style (exact, glob or regex)</td> </tr> <tr> <td style="border-right-style: solid;">hostspec</td> <td style="border-right-style: solid;">string</td> <td>Host specification as described in <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1)</td> </tr> <tr> <td style="border-right-style: solid;">context</td> <td style="border-right-style: solid;">number</td> <td>Web context number (optional like hostspec)</td> </tr> <tr> <td style="border-right-style: solid;">polltimeout</td> <td style="border-right-style: solid;">number</td> <td>Seconds of inactivity before context closed</td> </tr> <tr> <td style="border-right-style: solid;">client</td> <td style="border-right-style: solid;">string</td> <td>Request identifier sent back with response</td> </tr>
</table>
<p>Some PMAPI operations can be performed with an active instance domain profile which restricts (filters) the set of resulting instances returned, as described on <b><a href="/docs/linux/man/3-pmaddprofile/">pmAddProfile</a></b>(3).</p>
 <pre>$ curl -s http://localhost:44322/pmapi/profile?expr=add,indom=60.2,iname=1%20minute
{ &quot;context&quot;: 348734, &quot;success&quot;: true }</pre> <h3>GET <i>/pmapi/store</i> - <b><a href="/docs/linux/man/3-pmstore/">pmStore</a></b>(3)</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;">Parameters</td> <td style="text-align: center; border-right-style: solid;">Type</td> <td style="text-align: center;">Explanation</td> </tr> <tr> <td style="border-right-style: solid;">iname</td> <td style="border-right-style: solid;">string</td> <td>Comma-separated list of instance names</td> </tr> <tr> <td style="border-right-style: solid;">instance</td> <td style="border-right-style: solid;">number</td> <td>Comma-separated list of instance numbers</td> </tr> <tr> <td style="border-right-style: solid;">name</td> <td style="border-right-style: solid;">string</td> <td>An individual metric name</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">value</td> <td style="border-right-style: solid;">(any)</td> <td>New value for the given metric instance(s)</td> </tr> <tr> <td style="border-right-style: solid;">hostspec</td> <td style="border-right-style: solid;">string</td> <td>Host specification as described in <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1)</td> </tr> <tr> <td style="border-right-style: solid;">context</td> <td style="border-right-style: solid;">number</td> <td>Web context number (optional like hostspec)</td> </tr> <tr> <td style="border-right-style: solid;">polltimeout</td> <td style="border-right-style: solid;">number</td> <td>Seconds of inactivity before context closed</td> </tr> <tr> <td style="border-right-style: solid;">client</td> <td style="border-right-style: solid;">string</td> <td>Request identifier sent back with response</td> </tr>
</table>
<p>Some performance metrics allow their value to be modified, for example to re-initialize counters or to modify control variables.</p>
<p>This operation takes a single metric <i>name</i> to modify, and optionally specific <i>instance</i>s. The mandatory <i>value</i> will be interpreted according to the type of the metric being modified.</p>
<p>If successful, the response from these requests is a JSON document of the form:</p>
 <pre>$ curl -s http://localhost:44322/pmapi/store?name=pmcd.control.timeout&amp;value=10
{
  &quot;context&quot;: 348734,
  &quot;success&quot;: true
}</pre> <h3>GET <i>/pmapi/derive</i>: <b>pmAddDerived</b>(3)</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;">Parameters</td> <td style="text-align: center; border-right-style: solid;">Type</td> <td style="text-align: center;">Explanation</td> </tr> <tr> <td style="border-right-style: solid;">expr</td> <td style="border-right-style: solid;">string</td> <td>Derived metric expression</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">name</td> <td style="border-right-style: solid;">string</td> <td>New derived metric name</td> </tr> <tr> <td style="border-right-style: solid;">hostspec</td> <td style="border-right-style: solid;">string</td> <td>Host specification as described in <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1)</td> </tr> <tr> <td style="border-right-style: solid;">context</td> <td style="border-right-style: solid;">number</td> <td>Web context number (optional like hostspec)</td> </tr> <tr> <td style="border-right-style: solid;">polltimeout</td> <td style="border-right-style: solid;">number</td> <td>Seconds of inactivity before context closed</td> </tr> <tr> <td style="border-right-style: solid;">client</td> <td style="border-right-style: solid;">string</td> <td>Request identifier sent back with response</td> </tr>
</table>
<p>Create a new derived metric, as defined by the <b>pmAddDerived</b>(3) metric interface. Derived metrics are associated with the named context, or a new context is created and returned in the result.</p>
<p>This interface is one of the few that allows a POST to be used in place of a GET. In this case the HTTP POST request body may be used to provide one or more derived metrics specifications (all at once, across multiple lines, as a convenience).</p>
 <pre>$ curl -s http://localhost:44322/pmapi/derive?name=blkio.avgsz&amp;expr=disk.all.blktotal/disk.all.total | pmjson
{
  &quot;context&quot;: 348734,
  &quot;success&quot;: true
}
$ curl -s http://localhost:44322/pmapi/fetch?name=blkio.avgsz&amp;samples=2 | pmjson
{
  &quot;context&quot;: 348734,
  &quot;timestamp&quot;: 1547483648.2147428,
  &quot;values&quot;: [
    {
      &quot;pmid&quot;: &quot;511.0.27&quot;,
      &quot;name&quot;: &quot;blkio.avgsz&quot;,
      &quot;instances:&quot; [
        {
          &quot;instance&quot;: null,
          &quot;value&quot;: 9231
        }
      ]
    }
  ]
}</pre> <h3>GET <i>/pmapi/metrics</i>: <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3),<b>pmLookupLabels</b>(3), <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3)</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;">Parameters</td> <td style="text-align: center; border-right-style: solid;">Type</td> <td style="text-align: center;">Explanation</td> </tr> <tr> <td style="border-right-style: solid;">names</td> <td style="border-right-style: solid;">string</td> <td>Comma-separated list of metric names</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">times</td> <td style="border-right-style: solid;">boolean</td> <td>Append sample times (milliseconds since epoch)</td> </tr> <tr> <td style="border-right-style: solid;">context</td> <td style="border-right-style: solid;">number</td> <td>Web context number (optional like hostspec)</td> </tr> <tr> <td style="border-right-style: solid;">hostspec</td> <td style="border-right-style: solid;">string</td> <td>Host specification as described in <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1)</td> </tr> <tr> <td style="border-right-style: solid;">polltimeout</td> <td style="border-right-style: solid;">number</td> <td>Seconds of inactivity before context closed</td> </tr> <tr> <td style="border-right-style: solid;">client</td> <td style="border-right-style: solid;">string</td> <td>Request identifier sent back with response</td> </tr>
</table>
<p>This request is a subset of the style described in the ``OPEN METRICS AND OPEN TELEMETRY'' section, allowing a web context identifier to be passed as a parameter. It is otherwise very similar in terms of parameters and response handling, please refer to the earlier section for details.</p> <h2>ARCHIVE WEBHOOK - <b>LOGARCHIVE</b>(5)</h2>
<p>Remote archive push functionality is available via the <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) and <b>pmlogpush</b>(1) utilities. This is achieved through a series of HTTP POST operations to the API endpoints described here.</p>
<p>All requests in this group can be accompanied by an optional <i>client</i> parameter. The value passed in the request will be sent back in the response - all responses are in JSON object form and will include an additional top level &quot;client&quot; field.</p> <h3>GET <i>/logger/ping</i></h3>
<p>Basic liveness test for clients to check whether the server is up and supports the <i>/logger</i> API.</p> <h3>POST <i>/logger/label</i></h3>
<p>The body of this API is the machine-agnostic binary (on-disk) representation of a PCP archive label as described in <b>LOGARCHIVE</b>(5). Either version 2 and 3 are accepted, and the <i>volume</i> field of this stucture will be ignored - one API call suffices for all of the volumes of an archive, <b>pmproxy</b> ensures correct content is written for each.</p>
<p>This API returns a numeric token (LOGID) that must be used in all subsequent API interactions for this archive as described below.</p> <h3>POST <i>/logger/meta/LOGID</i></h3>
<p>The request body contains metadata file records as described in <b>LOGARCHIVE</b>.</p> <h3>POST <i>/logger/index/LOGID</i></h3>
<p>The request body contains temporal index records as described in <b>LOGARCHIVE</b>.</p> <h3>POST <i>/logger/volume/VOLID/LOGID</i></h3>
<p>The request body contains timestamped metric value samples, as described in <b>LOGARCHIVE</b>. The numeric volume (VOLID) to which these records is to be written is a mandatory part of the API endpoint.</p> <h2>NOTES</h2>
<p>For the REST APIs, errors generally result in HTTP-level error responses. Wherever possible, any PMAPI error string will also be provided in a message along with the response.</p>
<p>All responses will be returned using HTTP 1.1 protocol and with chunked encoding being used to stream responses that are larger than a configured maximum size. Compression will be used on responses whenever the client indicates appropriate support.</p>
<p>An <i>Access-Control-Allow-Origin: *</i> header is added to all REST API responses.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b>pmdaopenmetrics</b>(1), <b><a href="/docs/linux/man/1-pminfo/">pminfo</a></b>(1), <b>pmjson</b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1), <b>pmlogpush</b>(1), <b><a href="/docs/linux/man/1-pmproxy/">pmproxy</a></b>(1), <b>pmseries</b>(1), <b><a href="/docs/linux/man/3-pcpintro/">PCPIntro</a></b>(3), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) and <b>LOGARCHIVE</b>(5)</p>
