---
title: "pmdaresctrl(1)"
name: "pmdaresctrl"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdaresctrl/"
description: "pmdaresctrl – resctrl performance metrics domain agent (PMDA)"
---

<p><b>pmdaresctrl</b> - resctrl performance metrics domain agent (PMDA)</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_PMDAS_DIR/pmdaresctrl [-D debug] [-d domain] [-l logfile]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmdaresctrl</b> is a resctrl Performance Metrics Domain Agent (PMDA) which exposes performance metrics values from the /sys/fs/resctrl interface to provide information on the last level cache.</p>

<p>Further details on linux support for last level cache metrics can be found at <b>https://github.com/torvalds/linux/tree/master/Documentation/arch/x86/resctrl.rst</b>.</p> <h2>INSTALLATION</h2>
<p>If you want access to the names, help text and values for the resctrl performance metrics, do the following as root:</p>

<pre># cd $PCP_PMDAS_DIR/resctrl
# ./Install
</pre>
<p>If you want to undo the installation (and remove both PMDAs), do the following as root:</p>

<pre># cd $PCP_PMDAS_DIR/resctrl
# ./Remove
</pre>
<p><b>pmdaresctrl</b> is launched by <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and should never be executed directly. The Install and Remove scripts notify <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when the agent is installed or removed.</p> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_PMCDCONF_PATH</b></dt> 
<dd>command line options used to launch <b>pmdaresctrl</b></dd> 
<dt><b>$PCP_PMDAS_DIR/resctrl/help</b></dt> 
<dd>default help text file for the resctrl metrics</dd> 
<dt><b>$PCP_PMDAS_DIR/resctrl/Install</b></dt> 
<dd>installation script for the <b>pmdaresctrl</b> agent</dd> 
<dt><b>$PCP_PMDAS_DIR/resctrl/Remove</b></dt> 
<dd>undo installation script for the <b>pmdaresctrl</b> agent</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <b>/etc/pcp.conf</b> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5). In particular, the <b>$PCP_RESCTRL_DIR</b> may be set to change the default directory from <b>/sys/fs/resctrl</b>.</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5), <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5) and <b>resctrl</b>(1).</p>
