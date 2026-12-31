---

title: "pmdanvidia(1)"
name: "pmdanvidia"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdanvidia/"
description: "pmdanvidia – nvidia gpu metrics domain agent (PMDA)"
---

<p><b>pmdanvidia</b> - nvidia gpu metrics domain agent (PMDA)</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_PMDAS_DIR/nvidia/pmdanvidia [-D debug] [-d domain] [-l logfile] [-t interval]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmdanvidia</b> is a Performance Metrics Domain Agent (PMDA) which extracts performance metrics describing the metrics available on NVIDIA GPU cards via the NVML library.</p>
<p>The <b>nvidia</b> PMDA exports metrics that measure gpu activity, memory utilization, fan speed, etc on NVIDIA Tesla and Quadro cards. Metrics are unlikely to be available for consumer class cards.</p>
<p>A brief description of the <b>pmdanvidia</b> command line options follows:</p>
<dl> 
<dt><b>-d</b></dt> 
<dd>It is absolutely crucial that the performance metrics <i>domain</i> number specified here is unique and consistent. That is, <i>domain</i> should be different for every PMDA on the one host, and the same <i>domain</i> number should be used for the same PMDA on all hosts.</dd> 
<dt><b>-l</b></dt> 
<dd>Location of the log file. By default, a log file named <i>nvidia.log</i> is written in the current directory of <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when <b>pmdanvidia</b> is started, i.e. <b>$PCP_LOG_DIR/pmcd</b>. If the log file cannot be created or is not writable, output is written to the standard error instead.</dd> 
<dt><b>-t</b></dt> 
<dd>Enables and sets a sampling <i>interval</i> for automatic refreshing of metric values. The functionality is disabled by default, however this option allows a time interval to be specified on which all values are sampled - this has the effect of constantly updating the accumulating metrics, with the goal of assisting client tools such as <b><a href="/docs/linux/man/1-pcp-atop/">pcp-atop</a></b>(1) and <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) to observe sub-sample time changes in GPU and process state. Typically these tools have longer sampling intervals, and can thus 'miss' activity happening during their sampling interval.</dd>
</dl> <h2>INSTALLATION</h2>
<p>The <b>nvidia</b> PMDA is not installed and available by default. If you want to undo the installation, do the following as root:</p>

<pre># cd $PCP_PMDAS_DIR/nvidia
# ./Remove
</pre>
<p>If you want to establish access to the names, help text and values for the nvidia performance metrics once more, after removal, do the following as root:</p>

<pre># cd $PCP_PMDAS_DIR/nvidia
# ./Install
</pre>
<p><b>pmdanvidia</b> is launched by <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and should never be executed directly. The Install and Remove scripts notify <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when the agent is installed or removed.</p> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_PMCDCONF_PATH</b></dt> 
<dd>command line options used to launch <b>pmdanvidia</b></dd> 
<dt><b>$PCP_PMDAS_DIR/nvidia/help</b></dt> 
<dd>default help text file for the nvidia metrics</dd> 
<dt><b>$PCP_PMDAS_DIR/nvidia/Install</b></dt> 
<dd>installation script for the <b>pmdanvidia</b> agent</dd> 
<dt><b>$PCP_PMDAS_DIR/nvidia/Remove</b></dt> 
<dd>undo installation script for the <b>pmdanvidia</b> agent</dd> 
<dt><b>$PCP_LOG_DIR/pmcd/nvidia.log</b></dt> 
<dd>default log file for error messages and other information from <b>pmdanvidia</b></dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p>
<p>Debugging options specific to <b>pmdanvidia</b> are as follows:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Option</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">appl0</td> <td>interaction with <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">appl1</td> <td>loading the <i>libnvidia-ml</i> DSO</td> </tr> <tr> <td style="border-right-style: solid;">appl2</td> <td>trace <b><a href="/docs/linux/man/2-select/">select</a></b>(2) calls</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pcp-atop/">pcp-atop</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
