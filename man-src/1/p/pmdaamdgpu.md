---
title: "pmdaamdgpu(1)"
name: "pmdaamdgpu"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdaamdgpu/"
description: "pmdaamdgpu – AMD GPU metrics domain agent (PMDA)"
---

<p><b>pmdaamdgpu</b> - AMD GPU metrics domain agent (PMDA)</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_PMDAS_DIR/amdgpu/pmdaamdgpu [-D debug] [-d domain] [-l logfile] [-t interval]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmdaamdgpu</b> is a Performance Metrics Domain Agent (PMDA) which extracts performance metrics describing the metrics available on AMD GPU cards via the DRM library.</p>
<p>The <b>amdgpu</b> PMDA exports metrics that measure GPU activity, memory utilization, temperature, etc on GCN 1.2+ AMD GPUs.</p>
<p>A brief description of the <b>pmdaamdgpu</b> command line options follows:</p>
<dl> 
<dt><b>-d</b></dt> 
<dd>It is absolutely crucial that the performance metrics <i>domain</i> number specified here is unique and consistent. That is, <i>domain</i> should be different for every PMDA on the one host, and the same <i>domain</i> number should be used for the same PMDA on all hosts.</dd> 
<dt><b>-l</b></dt> 
<dd>Location of the log file. By default, a log file named <i>amdgpu.log</i> is written in the current directory of <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when <b>pmdaamdgpu</b> is started, i.e. <b>$PCP_LOG_DIR/pmcd</b>. If the log file cannot be created or is not writable, output is written to the standard error instead.</dd> 
<dt><b>-t</b></dt> 
<dd>Enables and sets a sampling <i>interval</i> for automatic refreshing of metric values. The functionality is disabled by default, however this option allows a time interval to be specified on which all values are sampled - this has the effect of constantly updating the accumulating metrics, with the goal of assisting client tools such as <b><a href="/docs/linux/man/1-pcp-atop/">pcp-atop</a></b>(1) and <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) to observe sub-sample time changes in GPU and process state. Typically these tools have longer sampling intervals, and can thus 'miss' activity happening during their sampling interval.</dd>
</dl> <h2>INSTALLATION</h2>
<p>The <b>amdgpu</b> PMDA is not installed and available by default. If you want to undo the installation, do the following as root:</p>

<pre># cd $PCP_PMDAS_DIR/amdgpu
# ./Remove
</pre>
<p>If you want to establish access to the names, help text and values for the AMD GPU performance metrics once more, after removal, do the following as root:</p>

<pre># cd $PCP_PMDAS_DIR/amdgpu
# ./Install
</pre>
<p><b>pmdaamdgpu</b> is launched by <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and should never be executed directly. The Install and Remove scripts notify <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when the agent is installed or removed.</p> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_PMCDCONF_PATH</b></dt> 
<dd>command line options used to launch <b>pmdaamdgpu</b></dd> 
<dt><b>$PCP_PMDAS_DIR/amdgpu/help</b></dt> 
<dd>default help text file for the amdgpu metrics</dd> 
<dt><b>$PCP_PMDAS_DIR/amdgpu/Install</b></dt> 
<dd>installation script for the <b>pmdaamdgpu</b> agent</dd> 
<dt><b>$PCP_PMDAS_DIR/amdgpu/Remove</b></dt> 
<dd>undo installation script for the <b>pmdaamdgpu</b> agent</dd> 
<dt><b>$PCP_LOG_DIR/pmcd/amdgpu.log</b></dt> 
<dd>default log file for error messages and other information from <b>pmdaamdgpu</b></dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to configure the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p>
<p>Debugging options specific to <b>pmdaamdgpu</b> are as follows:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Option</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">appl0</td> <td>interaction with <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1)</td> </tr> <tr> <td style="border-right-style: solid;">appl2</td> <td>trace <b><a href="/docs/linux/man/2-select/">select</a></b>(2) calls</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pcp-atop/">pcp-atop</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
