---
title: "pmdapodman(1)"
name: "pmdapodman"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdapodman/"
description: "pmdapodman – podman container performance metrics domain agent (PMDA)"
---

<p><b>pmdapodman</b> - podman container performance metrics domain agent (PMDA)</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_PMDAS_DIR/podman/pmdapodman [-D debug] [-d domain] [-l logfile]</code></pre><h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/1-podman/">podman</a></b>(1) is a utility for managing pods, containers and container images, following the container pod concept popularized by Kubernetes. <b>pmdapodman</b> is a Performance Metrics Domain Agent (PMDA) which extracts performance metrics describing the state of containers and pods managed by podman.</p>
<p>The <b>podman</b> PMDA exports metrics that measure information about individual containers and groups of containers, called pods.</p>
<p>A brief description of the <b>pmdapodman</b> command line options follows:</p>
<dl> 
<dt><b>-d</b></dt> 
<dd>It is absolutely crucial that the performance metrics <i>domain</i> number specified here is unique and consistent. That is, <i>domain</i> should be different for every PMDA on the one host, and the same <i>domain</i> number should be used for the same PMDA on all hosts.</dd> 
<dt><b>-l</b></dt> 
<dd>Location of the log file. By default, a log file named <i>podman.log</i> is written in the current directory of <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when <b>pmdapodman</b> is started, i.e. <b>$PCP_LOG_DIR/pmcd</b>. If the log file cannot be created or is not writable, output is written to the standard error instead.</dd>
</dl> <h2>INSTALLATION</h2>
<p>The <b>podman</b> PMDA is installed and available by default on Linux. If you want to undo the installation, do the following as root:</p>

<pre># cd $PCP_PMDAS_DIR/podman
# ./Remove
</pre>
<p>If you want to establish access to the names, help text and values for the podman performance metrics once more, after removal, do the following as root:</p>

<pre># cd $PCP_PMDAS_DIR/podman
# ./Install
</pre>
<p><b>pmdapodman</b> is launched by <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and should never be executed directly. The Install and Remove scripts notify <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when the agent is installed or removed.</p> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_PMCDCONF_PATH</b></dt> 
<dd>command line options used to launch <b>pmdapodman</b></dd> 
<dt><b>$PCP_PMDAS_DIR/podman/help</b></dt> 
<dd>default help text file for the podman metrics</dd> 
<dt><b>$PCP_PMDAS_DIR/podman/Install</b></dt> 
<dd>installation script for the <b>pmdapodman</b> agent</dd> 
<dt><b>$PCP_PMDAS_DIR/podman/Remove</b></dt> 
<dd>undo installation script for the <b>pmdapodman</b> agent</dd> 
<dt><b>$PCP_LOG_DIR/pmcd/podman.log</b></dt> 
<dd>default log file for error messages and other information from <b>pmdapodman</b></dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-podman/">podman</a></b>(1), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
