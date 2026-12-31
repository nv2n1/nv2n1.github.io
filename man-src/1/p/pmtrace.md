---

title: "pmtrace(1)"
name: "pmtrace"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmtrace/"
description: "pmtrace – command line performance instrumentation"
---

<p><b>pmtrace</b> - command line performance instrumentation</p> <h2>SYNOPSIS</h2>
<pre><code>pmtrace [-q?] [-c value | -e command | -v value] [-h host] [-S state] tag</code></pre><h2>DESCRIPTION</h2>
<p><b>pmtrace</b> provides a simple command line interface to the trace Performance Metrics Domain Agent (PMDA) and the associated <i>pcp_trace</i> library.</p>
<p>The default <b>pmtrace</b> behavior is to provide point trace data to the trace PMDA, using the <i>tag</i> argument as the identifying name associated with each trace point. The <i>tag</i> then becomes an instance identifier within the set of trace.point metrics.</p> <h2>OPTIONS</h2>
<p>The available command line options are:</p>
<dl> 
<dt><b>-c</b> <i>value</i></dt> 
<dd>Allow an arbitrary counter <i>value</i> to be exported through the trace.count metrics.</dd> 
<dt><b>-e</b> <i>command</i></dt> 
<dd>Allow an arbitrary <i>command</i> to be executed. This <i>command</i> will be measured as a transaction since it has well defined start and end points. The information is made available through the trace.transact metrics.</dd> 
<dt><b>-h</b> <i>host</i></dt> 
<dd>Sent the trace data to the trace PMDA running on <i>host</i>, rather than the localhost. This overrides use of the environment variable <b>PCP_TRACE_HOST</b>.</dd> 
<dt><b>-q</b></dt> 
<dd>Suppress messages from a successful trace, so that <b>pmtrace</b> runs quietly.</dd> 
<dt><b>-S</b> <i>state</i></dt> 
<dd>Enable internal debugging and tracing. The value of <i>state</i> is a bit-wise combination of debug flags as defined in <b>pmtracestate</b>(3), and may be specified using the decimal or hexadecimal syntax prescribed by <b><a href="/docs/linux/man/3-strtol/">strtol</a></b>(3).</dd> 
<dt><b>-v</b> <i>value</i></dt> 
<dd>Allow an arbitrary floating point <i>value</i> to be exported through the trace.observe metrics.</dd> 
<dt><b>-?</b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>All are generated on standard error and are intended to be self-explanatory.</p>
<p>The <b>pmtrace</b> exit status is always zero except when the <b>-e</b> option is in use, in which case the exit status of <i>command</i> is returned.</p> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_DEMOS_DIR/trace/pmtrace.c</b></dt> 
<dd>source code for <b>pmtrace</b></dd>
</dl> <h2>ENVIRONMENT</h2>
<p>Since <b>pmtrace</b> uses the <i>libpcp_trace</i> library routines, the environment variables <b>PCP_TRACE_HOST</b>, <b>PCP_TRACE_PORT</b>, and <b>PCP_TRACE_TIMEOUT</b> are all honored. Refer to <b><a href="/docs/linux/man/3-pmdatrace/">pmdatrace</a></b>(3) for a detailed description of the semantics of each.</p> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pmdatrace/">pmdatrace</a></b>(1), <b><a href="/docs/linux/man/1-pmprobe/">pmprobe</a></b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) and <b><a href="/docs/linux/man/3-pmdatrace/">pmdatrace</a></b>(3).</p>
