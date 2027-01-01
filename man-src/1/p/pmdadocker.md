---
title: "pmdadocker(1)"
name: "pmdadocker"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdadocker/"
description: "pmdadocker – docker performance metrics domain agent (PMDA)"
---

<p><b>pmdadocker</b> - docker performance metrics domain agent (PMDA)</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_PMDAS_DIR/docker/pmdadocker [-D debug] [-d domain] [-l logfile]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmdadocker</b> is a docker Performance Metrics Domain Agent (PMDA) which exposes performance metrics as reported from the Docker Remote API.</p>
<p>A brief description of the <b>pmdadocker</b> command line options follows:</p>
<dl> 
<dt><b>-d</b></dt> 
<dd>It is absolutely crucial that the performance metrics <i>domain</i> number specified here is unique and consistent. That is, <i>domain</i> should be different for every PMDA on the one host, and the same <i>domain</i> number should be used for the same PMDA on all hosts.</dd> 
<dt><b>-l</b></dt> 
<dd>Location of the log file. By default, a log file named <i>docker.log</i> is written in the current directory of <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when <b>pmdadocker</b> is started, i.e. <b>$PCP_LOG_DIR/pmcd</b>. If the log file cannot be created or is not writable, output is written to the standard error instead.</dd>
</dl>
<p>Remote API metric requests are activated automatically and are fetched on a timer. This timer is represented as a by <b>pmdadocker</b> via the <b>docker.control.timing.</b> By default, <b>pmdadocker</b> will be set to fetch on a 1 second interval.</p>
<p><b>pmdadocker</b> will iterate over three different <b>docker</b> remote API calls:</p>
<dl> 
<dt><b>/containers/$ID/json</b></dt> 
<dd>Container metrics regarding the current state of the container. Such as PID, name or if the container is running.</dd> 
<dt><b>/version</b></dt> 
<dd>Basic version metrics about the current docker daemon in use.</dd> 
<dt><b>/containers/$ID/stats?stream=0</b></dt> 
<dd>More in depth memory and cpu metrics of the container.</dd>
</dl> <h2>INSTALLATION</h2>
<p>If you want access to the names, help text and values for the docker performance metrics, do the following as root:</p>

<pre># cd $PCP_PMDAS_DIR/docker
# ./Install
</pre>
<p>If you want to undo the installation (and remove both PMDAs), do the following as root:</p>

<pre># cd $PCP_PMDAS_DIR/docker
# ./Remove
</pre>
<p><b>pmdadocker</b> is launched by <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and should never be executed directly. The Install and Remove scripts notify <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when the agent is installed or removed.</p> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_PMCDCONF_PATH</b></dt> 
<dd>command line options used to launch <b>pmdadocker</b></dd> 
<dt><b>$PCP_PMDAS_DIR/docker/help</b></dt> 
<dd>default help text file for the docker metrics</dd> 
<dt><b>$PCP_PMDAS_DIR/docker/Install</b></dt> 
<dd>installation script for the <b>pmdadocker</b> agent</dd> 
<dt><b>$PCP_PMDAS_DIR/docker/Remove</b></dt> 
<dd>undo installation script for the <b>pmdadocker</b> agent</dd> 
<dt><b>$PCP_LOG_DIR/pmcd/docker.log</b></dt> 
<dd>default log file for error messages and other information from <b>pmdadocker</b></dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <b>/etc/pcp.conf</b> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p>
<p>Debugging options specific to <b>pmdadocker</b> are as follows:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Option</td> <td>Description</td> </tr> <tr> <td style="border-right-style: solid;">appl1</td> <td>report failure to fetch stats via http</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5), <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5) and <b><a href="/docs/linux/man/1-docker/">docker</a></b>(1).</p>
