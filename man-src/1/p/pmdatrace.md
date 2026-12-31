---

title: "pmdatrace(1)"
name: "pmdatrace"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdatrace/"
description: "pmdatrace – application-level transaction performance metrics domain agent"
---

<p><b>pmdatrace</b> - application-level transaction performance metrics domain agent</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_PMDAS_DIR/trace/pmdatrace [-D debug] [-d domain] [-l logfile] [-A access] [-I port] [-M username] [-N buckets] [-T period] [-U units]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmdatrace</b> is a Performance Metrics Domain Agent (PMDA) which exports transaction performance metrics from application processes which use the <i>pcp_trace</i> library described in <b><a href="/docs/linux/man/3-pmdatrace/">pmdatrace</a></b>(3).</p>
<p>A brief description of the <b>pmdatrace</b> command line options follows:</p>
<dl> 
<dt><b>-d</b></dt> 
<dd>It is absolutely crucial that the performance metrics <i>domain</i> number specified here is unique and consistent. That is, <i>domain</i> should be different for every PMDA on the one host, and the same <i>domain</i> number should be used for the same PMDA on all hosts.</dd> 
<dt><b>-l</b></dt> 
<dd>Location of the log file. By default, a log file named <i>trace.log</i> is written in the current directory of <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when <b>pmdatrace</b> is started, i.e. <b>$PCP_LOG_DIR/pmcd</b>. If the log file cannot be created or is not writable, output is written to the standard error instead.</dd> 
<dt><b>-A</b></dt> 
<dd>Host-based access control for <b>pmdatrace</b>. <i>access</i> must be either an allow or deny specification, using either allow:hostspec:maxconns or disallow:hostspec, where `allow' and `disallow' are keywords, `hostspec' is a host specification conforming to the format used by both <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1), and `maxconns' is the maximum number of connections allowed from a given `hostspec'. Using a maximum connections of zero specifies an unlimited number of connections for the accompanying `hostspec'.</dd> 
<dt><b>-I</b></dt> 
<dd>Communicate with <i>pcp_trace</i> clients via the given Internet <i>port</i>. This can alternatively be specified by setting <b>$PCP_TRACE_PORT</b> in the environment to some valid port number (use of the <b>-I</b> option overrides this). The default port number is 4323.</dd> 
<dt><b>-T</b></dt> 
<dd><i>period</i> defines the aggregation period used to compute the recent averages and extrema. Specified as a time interval using the syntax described in <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) for the common <b>-t</b> PCP argument, e.g. <b>30 seconds</b> or <b>1 min</b>. The default is 60 seconds.</dd> 
<dt><b>-M</b></dt> 
<dd>User account under which to run the agent. The default is the unprivileged &quot;pcp&quot; account in current versions of PCP, but in older versions the superuser account (&quot;root&quot;) was used by default.</dd> 
<dt><b>-N</b></dt> 
<dd>Internally, the aggregation <i>period</i> is divided into <i>bucket</i> divisions, and the rolling average is recomputed every <i>period</i>/<i>bucket</i> seconds. For example, the defaults correspond to -T 60 and -N 12, which means the average is recomputed every five seconds for a period covering the prior 60 seconds.</dd> 
<dt><b>-U</b></dt> 
<dd>This option allows the dimension and scale associated with the observation value metric to be configured. <i>units</i> is a comma-separated string of six integer values, which are the space dimension, time dimension, count dimension, space scale, time scale, and count scale, respectively. The default dimension and scale is ``none'', which is equivalent to presenting ``0,0,0,0,0,0'' as the argument to -U. The units associated with a metric are most easily viewed using the -d (metric description) option to <b><a href="/docs/linux/man/1-pminfo/">pminfo</a></b>(1). The Install script described below steps through this option quite explicitly, so it is recommended that the Install script be used for building up the <i>units</i> specification.</dd>
</dl>
<p>Essentially, the exported metrics provide statistics on the time for completion of each transaction, and an average count of transactions completed and watch points passed over a given time <i>period</i>.</p> <h2>INSTALLATION</h2>
<p>In order for a host to export the names, help text and values for the Trace performance metrics, do the following as root:</p>

<pre># cd $PCP_PMDAS_DIR/trace
# ./Install
</pre>
<p>If you want to undo the installation, do the following as root:</p>

<pre># cd $PCP_PMDAS_DIR/trace
# ./Remove
</pre>
<p><b>pmdatrace</b> is launched by <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and should never be executed directly. The Install and Remove scripts notify <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when the agent is installed or removed.</p> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_PMCDCONF_PATH</b></dt> 
<dd>command line options used to launch <b>pmdatrace</b></dd> 
<dt><b>$PCP_PMDAS_DIR/trace/help</b></dt> 
<dd>default help text file for the trace metrics</dd> 
<dt><b>$PCP_DEMOS_DIR/trace/*</b></dt> 
<dd>example programs which use the <i>pcp_trace</i> library</dd> 
<dt><b>$PCP_PMDAS_DIR/trace/Install</b></dt> 
<dd>installation script for the <b>pmdatrace</b> agent</dd> 
<dt><b>$PCP_PMDAS_DIR/trace/Remove</b></dt> 
<dd>undo installation script for <b>pmdatrace</b></dd> 
<dt><b>$PCP_LOG_DIR/pmcd/trace.log</b></dt> 
<dd>default log file for error messages and other information from <b>pmdatrace</b></dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <b>/etc/pcp.conf</b> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p>
<p>Debugging options specific to <b>pmdatrace</b> are as follows:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Option</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">appl0</td> <td>authentication parsing, client changes, IPC, metric data and metadata refreshes</td> </tr> <tr> <td style="border-right-style: solid;">appl1</td> <td>raw data for rate metrics</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pmtrace/">pmtrace</a></b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) and <b><a href="/docs/linux/man/3-pmdatrace/">pmdatrace</a></b>(3).</p>
